"""The organism.  Each round it decides what to try (which n, which kind of
birth, how hard to compress), runs those episodes in parallel, and learns from
what came back.

episode  =  birth (a starting body)  ->  reflexes (C++ basin hopping at a target
side)  ->  squeeze (LP down to a jammed real packing)  ->  offer to memory.
A new best is only announced after the exact certificate passes.

Choices are made by UCB bandits; all randomness is a deterministic stream keyed
by (seed, episode number), so a run with a fixed episode count replays exactly.
"""
import json
import math
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from . import core, genesis
from .certify import certify
from .memory import Memory
from .squeeze import squeeze
from .tables import grid_side

BIRTHS = ["scatter", "crystal", "evolve", "shake", "from_above", "from_below", "graft", "strip"]
SQUEEZES = [-0.06, -0.015, 0.001, 0.006, 0.02, 0.07]      # target = best - value


def ucb(stats, keys, c=0.6):
    total = sum(stats.get(k, [0, 0])[0] for k in keys) + 1
    def score(k):
        tries, reward = stats.get(k, [0, 0])
        if tries == 0:
            return 1e9
        return reward / tries + c * math.sqrt(math.log(total) / tries) * 0.25
    return max(keys, key=score)


def _bump(stats, key, tries, reward, decay=0.995):
    t, r = stats.get(key, [0, 0])
    stats[key] = [t * decay + tries, r * decay + reward]


def run_episode(job):
    """Pure function of the job (runs in a worker process)."""
    n, L, z = job["n"], job["target"], job["state"]
    z = z.copy()
    t0 = time.time()
    tries = np.zeros(len(core.OPS), dtype=int); wins = tries.copy(); hops = 0; E = 0.0
    if job["birth"] != "strip":
        z, E, hops, tries, wins = core.hop(z, L, job["seed"], job["hops"], job["weights"], iters=job["iters"])
    out = {"n": n, "birth": job["birth"], "delta": job["delta"], "target": L, "energy": E, "hops": hops,
           "tries": tries.tolist(), "wins": wins.tolist(), "side": None, "state": None, "forces": None}
    if E < 0.05:
        zz, side, info = squeeze(z, radius=0.02, max_iter=job["squeeze_iters"], want_forces=True)
        if zz is not None:
            out["side"] = side; out["state"] = zz; out["forces"] = info.get("forces")
    out["seconds"] = time.time() - t0
    return out


class Organism:
    def __init__(self, memory_dir, targets, seed=1, workers=1, hops=150, iters=700, log=print):
        self.m = Memory(memory_dir)
        self.targets = list(targets)
        self.seed, self.workers, self.hops, self.iters, self.log = seed, workers, hops, iters, log

    # ---------------------------------------------------------- decisions
    def _available(self, n):
        a = ["scatter", "crystal"]
        e = self.m.elites(n)
        if e:
            a += ["evolve", "shake"]
        if len(e) >= 3:
            a.append("graft")
        if self.m.elites(n + 1):
            a.append("from_above")
        if self.m.elites(n - 1):
            a.append("from_below")
        if self._strip_donor(n):
            a.append("strip")
        return a

    def _strip_donor(self, n):
        k = grid_side(n)
        best = self.m.best(n)
        limit = best["side"] if best else float(k)
        options = []
        for m in range(max(1, n - 2 * k - 1), n):
            b = self.m.best(m)
            if b and b["side"] + 1 < limit - 1e-7 and n - m <= 2 * int(b["side"] + 1e-9) + 1:
                options.append((b["side"], m))
        return min(options)[1] if options else None

    def _choose_n(self, pending):
        stats = self.m.d["nstats"]
        view = {str(n): [stats.get(str(n), [0, 0])[0] + pending.get(n, 0), stats.get(str(n), [0, 0])[1]]
                for n in self.targets}
        return int(ucb(view, [str(n) for n in self.targets], c=2.0))

    def _make_job(self, episode, pending_n, pending_arm):
        rng = np.random.default_rng([self.seed, episode])
        n = self._choose_n(pending_n)
        pending_n[n] = pending_n.get(n, 0) + 1
        arms = self.m.d["arms"].setdefault(str(n), {})
        pend = pending_arm.setdefault(n, {})
        def view(keys):
            return {k: [arms.get(k, [0, 0])[0] + pend.get(k, 0), arms.get(k, [0, 0])[1]] for k in keys}
        avail = self._available(n)
        birth = ucb(view(avail), avail)
        pend[birth] = pend.get(birth, 0) + 1
        dkeys = ["d%g" % d for d in SQUEEZES]
        dk = ucb(view(dkeys), dkeys)
        pend[dk] = pend.get(dk, 0) + 1
        delta = SQUEEZES[dkeys.index(dk)]

        best = self.m.best(n)
        ref = best["side"] if best else float(grid_side(n))
        L = max(ref - delta * float(rng.uniform(0.5, 1.5)), math.sqrt(n) * 1.001)
        e = self.m.elites(n)
        parent = e[int(len(e) * rng.random() ** 2)] if e else None
        hops = self.hops

        def scaled(rec):
            z = np.array(rec["state"]); z[:, :2] *= L / rec["side"]
            return z

        if birth == "scatter":
            z = genesis.scatter(n, L, rng)
        elif birth == "crystal":
            z = genesis.crystal(n, L, rng)
        elif birth == "evolve":
            z = scaled(parent)
        elif birth == "shake":
            z = scaled(parent)
            z[:, :2] += rng.normal(0, 0.25, (n, 2)); z[:, 2] += rng.normal(0, 0.25, n)
        elif birth == "graft":
            i, j = rng.choice(len(e), 2, replace=False)
            z = genesis.graft(np.array(e[i]["state"]), e[i]["side"], np.array(e[j]["state"]), e[j]["side"], n, L, rng)
        elif birth == "from_above":
            p = self.m.elites(n + 1)[int(rng.integers(0, min(3, len(self.m.elites(n + 1)))))]
            f = np.array(p["forces"]) if p.get("forces") else None
            z = genesis.remove_one(scaled(p), f, rng)
        elif birth == "from_below":
            p = self.m.elites(n - 1)[int(rng.integers(0, min(3, len(self.m.elites(n - 1)))))]
            z = genesis.add_one(scaled(p), L, rng)
        else:
            donor = self.m.best(self._strip_donor(n))
            L = donor["side"] + 1
            z = genesis.l_strip(np.array(donor["state"]), donor["side"], n)

        ops = self.m.d["ops"]
        w = np.array([(ops.get(o, [0, 0])[1] + 1.0) / (ops.get(o, [0, 0])[0] + 25.0) for o in core.OPS])
        w = 0.85 * w / w.sum() + 0.15 / len(w)
        return {"n": n, "birth": birth, "delta": delta, "target": float(L), "state": z, "weights": w,
                "seed": int(rng.integers(0, 2 ** 62)), "hops": hops, "iters": self.iters, "squeeze_iters": 120}

    # ------------------------------------------------------------ learning
    def _absorb(self, r):
        n = r["n"]
        self.m.d["episodes"] += 1
        outcome = None
        if r["side"] is not None and r["side"] <= grid_side(n) + 0.35:
            best = self.m.best(n)
            cert = None
            if best is None or r["side"] < best["side"] - 1e-9:
                cert = certify(r["state"])               # conscience: no certificate, no claim
                r["side"] = max(r["side"], float(cert["side_upper_bound"]) - 1e-9)
            outcome = self.m.offer(n, r["side"], r["state"], r["birth"], r["forces"])
            if outcome == "best":
                cert = cert or certify(r["state"])
                with open("%s/certificates/n%d.json" % (self.m.path, n), "w") as fh:
                    json.dump(cert, fh)
                self.m.d["certified"][str(n)] = cert["side_upper_bound"]
                gain = (best["side"] - r["side"]) if best else None
                self.m.journal({"episode": self.m.d["episodes"], "n": n, "side": r["side"],
                                "certified": cert["side_upper_bound"], "birth": r["birth"], "gain": gain})
                if r["side"] < grid_side(n) - 1e-6 and (gain is None or gain > 1e-6):
                    self.log("  ep %-6d n=%-4d new best %.9f  (%s)" % (self.m.d["episodes"], n, r["side"], r["birth"]))
        reward = {"best": 1.0, "elite": 0.25, None: 0.0}[outcome]
        arms = self.m.d["arms"].setdefault(str(n), {})
        _bump(arms, r["birth"], 1, reward)
        _bump(arms, "d%g" % r["delta"], 1, reward)
        _bump(self.m.d["nstats"], str(n), 1, reward, decay=0.99)
        for o, t, w in zip(core.OPS, r["tries"], r["wins"]):
            _bump(self.m.d["ops"], o, t, w, decay=1.0 - 1e-3)

    # ---------------------------------------------------------------- life
    def live(self, minutes=None, episodes=None, on_round=None):
        t0 = time.time(); done = 0; last = t0
        batch = max(1, self.workers * 3)
        with ProcessPoolExecutor(self.workers) as ex:
            while (minutes is None or time.time() - t0 < minutes * 60) and (episodes is None or done < episodes):
                pn, pa = {}, {}
                k = batch if episodes is None else min(batch, episodes - done)
                base = self.m.d["episodes"]
                jobs = [self._make_job(base + i, pn, pa) for i in range(k)]
                for r in ex.map(run_episode, jobs):
                    self._absorb(r)
                done += k
                if time.time() - last > 15:
                    self.m.save(); last = time.time()
                    if on_round:
                        on_round(self)
        self.m.save()
        if on_round:
            on_round(self)
        return done, time.time() - t0
