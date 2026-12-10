"""Squeeze: sequential linear programming down to a jammed local optimum.

Each step picks, for every nearby pair, the face that currently separates it
best, linearises the four corner constraints, and asks an LP (HiGHS) for the
move that shrinks the box most inside a trust region.  The moved state is then
made truly feasible by inflation, and the step is kept only if that feasible
side went down.  So the side is monotone and every iterate is a real packing.

The LP's dual multipliers are contact forces.  That is the engine's sense of
touch.  In a degenerate jam the forces are not unique, so a square that carries
none in this solution ("unloaded") is either free to move or merely redundant.
"""
import time

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

from .geometry import SQ2, corners, face_normals, near_pairs, normalise


def _linearise(z, L, radius):
    n = len(z)
    ox, oy = corners(z)
    X, Y = z[:, 0][:, None] + ox, z[:, 1][:, None] + oy
    rows, cols, vals, rhs, owners = [], [], [], [], []
    count = 0
    # Within the trust region no constraint value can change by more than about
    # 8*radius, so anything slacker than that cannot become active and is dropped.
    window = 12 * radius + 1e-11

    # walls, written as  A d <= b
    for axis, V, dV in ((0, X, -oy), (1, Y, ox)):
        for upper in (False, True):
            slack = (L - V) if upper else V
            i, k = np.nonzero(slack < window)
            m = len(i)
            r = np.arange(count, count + m)
            sg = 1.0 if upper else -1.0
            rows += [r, r]
            cols += [3 * i + axis, 3 * i + 2]
            vals += [np.full(m, sg), sg * dV[i, k]]
            if upper:
                rows.append(r); cols.append(np.full(m, 3 * n)); vals.append(np.full(m, -1.0))
            rhs.append(slack[i, k])
            owners.append(np.stack([i, i], axis=1))
            count += m

    P = near_pairs(z, SQ2 + window)
    if len(P):
        i, j = P[:, 0], P[:, 1]
        gaps, normals, vals_all = [], [], []
        for A, B in ((i, j), (j, i)):
            N = face_normals(z[A, 2])                          # (m,4,2)
            qx = X[B] - z[A, 0][:, None]                       # (m,4 corners)
            qy = Y[B] - z[A, 1][:, None]
            v = N[:, :, 0:1] * qx[:, None, :] + N[:, :, 1:2] * qy[:, None, :] - 0.5
            gaps.append(v.min(axis=2)); normals.append(N); vals_all.append(v)
        G = np.concatenate(gaps, axis=1)                       # (m,8)
        pick = G.argmax(axis=1)
        mm = np.arange(len(P))
        side = pick // 4
        f = pick % 4
        A = np.where(side == 0, i, j)
        B = np.where(side == 0, j, i)
        N = np.where(side[:, None, None] == 0, normals[0], normals[1])[mm, f]
        v = np.where(side[:, None, None] == 0, vals_all[0][mm, f][:, None, :],
                     vals_all[1][mm, f][:, None, :])[:, 0, :]  # (m,4)
        pm, k = np.nonzero(v < window)
        m = len(pm)
        r = np.arange(count, count + m)
        a, b = A[pm], B[pm]
        mx, my = N[pm, 0], N[pm, 1]
        rx, ry = ox[b, k], oy[b, k]
        qx, qy = X[b, k] - z[a, 0], Y[b, k] - z[a, 1]
        # value + grad.d >= 0   ->   -grad.d <= value
        rows += [r] * 6
        cols += [3 * b, 3 * b + 1, 3 * a, 3 * a + 1, 3 * b + 2, 3 * a + 2]
        vals += [-mx, -my, mx, my, -(mx * (-ry) + my * rx), -(-my * qx + mx * qy)]
        rhs.append(v[pm, k])
        owners.append(np.stack([a, b], axis=1))
        count += m

    Am = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))),
                    shape=(count, 3 * n + 1)).tocsr()
    return Am, np.concatenate(rhs), np.concatenate(owners)


def _solve(z, L, radius, limit=30.0, method="highs"):
    n = len(z)
    A, b, owners = _linearise(z, L, radius)
    c = np.zeros(3 * n + 1); c[-1] = 1.0
    # solved in units of the radius, so solver tolerances stay relative to the step
    bounds = np.empty((3 * n + 1, 2))
    bounds[:, 0] = -1.0; bounds[:, 1] = 1.0
    bounds[-1] = (-4.0, 4.0)
    return linprog(c, A_ub=A, b_ub=b / radius, bounds=bounds, method=method,
                   options={"time_limit": limit}), owners


def contact_forces(z, L, radius=1e-6):
    """Share of the LP dual (contact force) carried by each square at a jammed state."""
    n = len(z)
    res, owners = _solve(z, L, radius)
    if res.status != 0:
        return None
    lam = np.maximum(-res.ineqlin.marginals, 0.0)
    forces = np.zeros(n)
    np.add.at(forces, owners[:, 0], lam)
    np.add.at(forces, owners[:, 1], lam)
    return forces


def squeeze(state, max_iter=120, radius=0.02, tol=1e-12, want_forces=False, deadline=None):
    """Return (state, side, info).  `state` may overlap slightly."""
    z, L = normalise(np.array(state, dtype=float))
    if z is None:
        return None, np.inf, {}
    n = len(z)
    it = 0
    for it in range(max_iter):
        if deadline is not None and time.time() > deadline:
            break
        limit = 30.0 if deadline is None else max(2.0, min(30.0, deadline - time.time()))
        res, _ = _solve(z, L, radius, limit)
        if res.status != 0:
            radius *= 0.25
            if radius < 1e-11:
                break
            continue
        predicted = -res.fun * radius
        d = res.x[:-1].reshape(n, 3) * radius
        zn, Ln = normalise(z + d)
        if Ln < L - 1e-14:
            ratio = (L - Ln) / max(predicted, 1e-300)
            z, L = zn, Ln
            if ratio > 0.6:
                radius = min(radius * 2.5, 0.08)
            elif ratio < 0.2:
                radius *= 0.5
        else:
            radius *= 0.2
        if radius < 1e-11 or predicted < tol:
            break
    info = {"iterations": it + 1}
    if want_forces:
        forces = contact_forces(z, L)
        if forces is not None:
            info["forces"] = forces
            info["unloaded"] = [int(k) for k in np.nonzero(forces < 1e-9)[0]]
    return z, L, info
