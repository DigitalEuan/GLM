"""Float geometry shared by the squeeze, the senses and the brain.

A state is an (n,3) array of (x, y, theta); a packing's side is the side of the
smallest axis-parallel square covering all corners.
"""
import numpy as np
from scipy.spatial import cKDTree

HALF = np.array([(0.5, 0.5), (-0.5, 0.5), (-0.5, -0.5), (0.5, -0.5)])
SQ2 = 2.0 ** 0.5


def corners(z):
    c, s = np.cos(z[:, 2]), np.sin(z[:, 2])
    ox = np.outer(c, HALF[:, 0]) - np.outer(s, HALF[:, 1])
    oy = np.outer(s, HALF[:, 0]) + np.outer(c, HALF[:, 1])
    return ox, oy


def near_pairs(z, reach):
    if len(z) < 2:
        return np.zeros((0, 2), dtype=int)
    return cKDTree(z[:, :2]).query_pairs(reach, output_type="ndarray")


def face_normals(theta):
    """(m,4,2) outward normals of the four faces."""
    a = theta[:, None] + np.arange(4)[None, :] * (np.pi / 2)
    return np.stack([np.cos(a), np.sin(a)], axis=2)


def inflation(z):
    """Smallest factor >= 1 for the centres that removes every overlap.

    For each pair: over the faces m of either square with m.(pB-pA) > 0, the pair
    is separated once  s * m.(pB-pA) >= 1/2 + extent_B(m).
    """
    P = near_pairs(z, SQ2 + 1e-9)
    if not len(P):
        return 1.0
    i, j = P[:, 0], P[:, 1]
    d = z[j, :2] - z[i, :2]
    best = np.full(len(P), np.inf)
    delta = z[j, 2] - z[i, 2]
    need = 0.5 + 0.5 * (np.abs(np.cos(delta)) + np.abs(np.sin(delta)))
    for owner, sign in ((i, 1.0), (j, -1.0)):
        proj = sign * np.einsum("mfk,mk->mf", face_normals(z[owner, 2]), d)
        with np.errstate(divide="ignore", invalid="ignore"):
            s = np.where(proj > 1e-9, need[:, None] / proj, np.inf)
        best = np.minimum(best, s.min(axis=1))
    return float(max(1.0, best.max()))


def normalise(z):
    """Make a state feasible by inflation, shift it to the origin; return (z, side)."""
    s = inflation(z)
    if not np.isfinite(s):
        return None, np.inf
    z = z.copy()
    z[:, :2] *= s
    ox, oy = corners(z)
    X, Y = z[:, 0][:, None] + ox, z[:, 1][:, None] + oy
    w, h = X.max() - X.min(), Y.max() - Y.min()
    L = max(w, h)
    z[:, 0] += -X.min() + (L - w) / 2
    z[:, 1] += -Y.min() + (L - h) / 2
    return z, float(L)


def tilted_count(z, tol=1e-4):
    a = np.mod(z[:, 2], np.pi / 2)
    return int(np.sum(np.minimum(a, np.pi / 2 - a) > tol))
