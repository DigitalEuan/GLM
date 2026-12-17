"""run_v10.py -- driver for the Spatial-Substrate Computer (scripts/arc/v10/ssc10).

Feeds puzzles to long-lived solver processes, validates every returned program
with the independent rule checker, and appends one checkpoint record per puzzle.

usage: python3 run_v10.py --out OUT.jsonl [--workers 2]
                          [--extra "--motifs /path/motifs.json"]
"""
import argparse
import json
import os
import queue
import subprocess
import sys
import threading
import time

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from elf_validation import load_puzzles as load_local_puzzles, validate_program  # noqa: E402

BIN = os.environ.get("ELF_SOLVER", os.path.join(ROOT, "bin", "ssc10"))
MOTIFS = os.environ.get("ELF_MOTIFS", os.path.join(ROOT, "motifs.json"))


def load_puzzles(path):
    return {pid: (p.seeds, p.targets, p.value_limit, p.registers, p)
            for pid, p in load_local_puzzles(path).items()}


def to_line(pid, seeds, targets, limit):
    return " ".join([pid, str(limit), str(len(seeds)), str(len(targets))]
                    + [str(x) for x in seeds] + [str(x) for x in targets])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--puzzles", default=os.path.join(ROOT, "puzzles.csv"))
    ap.add_argument("--binary", default=BIN)
    ap.add_argument("--motifs", default=MOTIFS)
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--extra", default="")
    ap.add_argument("--skip-done", action="store_true",
                    help="skip ids already present in --out (resume an interrupted benchmark)")
    a = ap.parse_args()
    pz = load_puzzles(a.puzzles)
    ids = sorted(pz)
    if a.skip_done and os.path.exists(a.out):
        done = set()
        for line in open(a.out):
            try:
                done.add(json.loads(line)["id"])
            except (json.JSONDecodeError, KeyError):
                continue
        ids = [i for i in ids if i not in done]
        print(f"resuming: {len(ids)} puzzles left", flush=True)
    args = a.extra.split()
    if "--motifs" not in args:
        args = ["--motifs", a.motifs] + args
    else:
        args[args.index("--motifs") + 1] = a.motifs
    q = queue.Queue()
    for i in ids:
        q.put(i)
    for _ in range(a.workers):
        q.put(None)
    lock = threading.Lock()
    out = open(a.out, "a")
    stats = {"n": 0, "tot": 0, "invalid": 0, "waves": 0, "pruned": 0, "h": 0, "d": 0, "v": 0, "rail": 0}

    def run_worker():
        proc = subprocess.Popen([a.binary] + args, stdin=subprocess.PIPE,
                                stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                text=True, bufsize=1)
        while True:
            pid = q.get()
            if pid is None:
                proc.stdin.close()
                proc.wait()
                return
            seeds, targets, limit, regs, row = pz[pid]
            proc.stdin.write(to_line(pid, seeds, targets, limit) + "\n")
            proc.stdin.flush()
            ans = proc.stdout.readline()
            if not ans:
                with lock:
                    stats["invalid"] += 1
                    print(f"{pid}: solver died", flush=True)
                return
            res = json.loads(ans)
            prog = res.get("program") or []
            validation = validate_program(row, prog)
            n, err = validation.instructions, validation.error
            rec = {
                "id": pid, "n_targets": len(targets),
                "instructions": n if n is not None else 10 ** 9,
                "valid": err is None, "error": err,
                "seconds": round(res["seconds"], 3), "engine": "spatial-v10",
                "waves": res.get("waves", 0), "wires": res.get("wires", 0),
                "pruned": res.get("pruned", 0),
                "h": res.get("h", 0), "d": res.get("d", 0), "v": res.get("v", 0),
                "rail": res.get("rail", 0), "multi": res.get("multi", 0),
                "_program": prog,
            }
            with lock:
                out.write(json.dumps(rec) + "\n")
                out.flush()
                stats["n"] += 1
                if err is None:
                    stats["tot"] += n
                    for k in ("waves", "pruned", "h", "d", "v", "rail"):
                        stats[k] += rec[k]
                else:
                    stats["invalid"] += 1
                    print(f"{pid}: INVALID {err}", flush=True)

    ths = [threading.Thread(target=run_worker) for _ in range(a.workers)]
    t0 = time.time()
    for t in ths:
        t.start()
    for t in ths:
        t.join()
    out.close()
    print(f"done {stats['n']} puzzles in {time.time() - t0:.0f}s: "
          f"valid {stats['tot']} instr, invalid {stats['invalid']}; "
          f"waves {stats['waves']}, wires H {stats['h']} D {stats['d']} V {stats['v']} rail {stats['rail']}, "
          f"pruned {stats['pruned']}")


if __name__ == "__main__":
    main()
