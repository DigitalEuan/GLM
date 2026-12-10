"""Ways a new body can be born.  All take a numpy Generator, so every birth is
reproducible from (n, episode number, run seed)."""
import math

import numpy as np

from .geometry import corners
from .tables import grid_side

Q = math.pi / 2


def _angles(rng, m):
    base = rng.uniform(0, Q)
    kind = rng.integers(0, 4, m)
    a = np.where(kind == 0, 0.0, rng.uniform(0, Q, m))
    a = np.where(kind == 1, math.pi / 4, a)
    return np.where(kind == 2, base, a)


def scatter(n, L, rng):
    """Uniform random bodies."""
    z = np.empty((n, 3))
    z[:, :2] = rng.uniform(0.5, max(L - 0.5, 0.51), (n, 2))
    z[:, 2] = _angles(rng, n)
    return z


def crystal(n, L, rng):
    """A square lattice with holes, with one tilted grain (disc or diagonal band)."""
    k = grid_side(n)
    cells = np.array([(i, j) for i in range(k) for j in range(k)], dtype=float)
    cells = cells[rng.permutation(len(cells))[:n]]
    z = np.zeros((n, 3))
    z[:, :2] = (cells + 0.5) * (L / k)
    tilt = math.pi / 4 if rng.random() < 0.6 else rng.uniform(0.1, Q - 0.1)
    if rng.random() < 0.5:                              # diagonal band
        s = 1.0 if rng.random() < 0.5 else -1.0
        d = z[:, 0] - s * z[:, 1] - (0 if s > 0 else L)
        hit = np.abs(d - rng.normal(0, 0.5)) < rng.uniform(0.6, 2.2)
    else:                                               # disc grain
        c = rng.uniform(0.25 * L, 0.75 * L, 2)
        hit = np.linalg.norm(z[:, :2] - c, axis=1) < rng.uniform(0.8, 0.45 * L + 0.8)
    z[hit, 2] = tilt
    z[:, :2] += rng.normal(0, 0.08, (n, 2))
    z[:, 2] += rng.normal(0, 0.03, n)
    return z


def void_point(z, L, rng, samples=600):
    p = rng.uniform(0.4, max(L - 0.4, 0.41), (samples, 2))
    d = np.linalg.norm(p[:, None, :] - z[None, :, :2], axis=2).min(axis=1) if len(z) else np.ones(samples)
    wall = 2 * np.minimum(p, L - p).min(axis=1)
    return p[np.argmax(np.minimum(d, wall))]


def remove_one(z, forces, rng):
    """Child with one square fewer: prefer one that carries no force."""
    if forces is not None and rng.random() < 0.7:
        order = np.argsort(forces + 1e-6 * rng.random(len(z)))
        k = order[rng.integers(0, min(4, len(z)))]
    else:
        k = rng.integers(0, len(z))
    return np.delete(z, k, axis=0)


def add_one(z, L, rng):
    """Child with one square more, born in the largest void."""
    p = void_point(z, L, rng)
    a = z[rng.integers(0, len(z)), 2] if len(z) and rng.random() < 0.6 else _angles(rng, 1)[0]
    return np.vstack([z, [p[0], p[1], a]])


def graft(a, La, b, Lb, n, L, rng):
    """Cut two parents along one random line and join the halves."""
    t = rng.uniform(0, 2 * math.pi)
    u = np.array([math.cos(t), math.sin(t)])
    A = a.copy(); A[:, :2] *= L / La
    B = b.copy(); B[:, :2] *= L / Lb
    if rng.random() < 0.5:                               # random mirror of one parent
        B[:, 0] = L - B[:, 0]; B[:, 2] = -B[:, 2]
    pa = (A[:, :2] - L / 2) @ u
    cut = np.quantile(pa, rng.uniform(0.25, 0.75))
    child = np.vstack([A[pa <= cut], B[(B[:, :2] - L / 2) @ u > cut]])
    while len(child) > n:
        d = np.linalg.norm(child[:, None, :2] - child[None, :, :2], axis=2) + 9 * np.eye(len(child))
        child = np.delete(child, int(np.argmin(d.min(axis=1))), axis=0)
    while len(child) < n:
        child = add_one(child, L, rng)
    return child


def l_strip(z, L, n_target):
    """Exact growth: wrap a unit-wide L-shaped strip round a packing of side L,
    giving side L+1 and room for 2*floor(L)+1 more squares.  Returns None if
    that is not enough to reach n_target."""
    m = n_target - len(z)
    k = int(math.floor(L + 1e-9))
    if m < 0 or m > 2 * k + 1:
        return None
    ox, oy = corners(z)
    z = z.copy()
    z[:, 0] -= (z[:, 0][:, None] + ox).min(); z[:, 1] -= (z[:, 1][:, None] + oy).min()
    cells = [(i + 0.5, L + 0.5) for i in range(k)] + [(L + 0.5, j + 0.5) for j in range(k)] + [(L + 0.5, L + 0.5)]
    new = np.array([(x, y, 0.0) for x, y in cells[:m]]).reshape(-1, 3)
    return np.vstack([z, new])
