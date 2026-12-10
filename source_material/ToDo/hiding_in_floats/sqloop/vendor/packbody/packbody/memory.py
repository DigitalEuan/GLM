"""What the body remembers: elite packings per n, which habits paid, a journal."""
import json
import os

import numpy as np

KEEP = 16


class Memory:
    def __init__(self, path):
        self.path = path
        os.makedirs(os.path.join(path, "certificates"), exist_ok=True)
        self.file = os.path.join(path, "memory.json")
        self.d = {"episodes": 0, "elites": {}, "arms": {}, "ops": {}, "nstats": {}, "certified": {}}
        if os.path.exists(self.file):
            with open(self.file) as fh:
                self.d.update(json.load(fh))

    def save(self):
        tmp = self.file + ".tmp"
        with open(tmp, "w") as fh:
            json.dump(self.d, fh)
        os.replace(tmp, self.file)

    def journal(self, rec):
        with open(os.path.join(self.path, "journal.jsonl"), "a") as fh:
            fh.write(json.dumps(rec) + "\n")

    def elites(self, n):
        return self.d["elites"].get(str(n), [])

    def best(self, n):
        e = self.elites(n)
        return e[0] if e else None

    def offer(self, n, side, state, born, forces=None):
        """Returns 'best', 'elite' or None."""
        e = self.d["elites"].setdefault(str(n), [])
        if any(abs(x["side"] - side) < 2e-7 for x in e):
            if e and side < e[0]["side"] - 1e-10:
                pass
            else:
                return None
        better = not e or side < e[0]["side"] - 1e-9
        if len(e) >= KEEP and side >= e[-1]["side"]:
            return None
        rec = {"side": side, "state": np.asarray(state).tolist(), "born": born,
               "episode": self.d["episodes"]}
        if forces is not None:
            rec["forces"] = np.asarray(forces).tolist()
        e[:] = [x for x in e if abs(x["side"] - side) >= 2e-7]
        e.append(rec)
        e.sort(key=lambda x: x["side"])
        del e[KEEP:]
        return "best" if better else "elite"
