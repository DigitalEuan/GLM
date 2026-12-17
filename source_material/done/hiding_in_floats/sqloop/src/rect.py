"""The squeeze for a rectangle [0, w+f] x [0, h+f]: minimise the bloat f.

Derived from PackBody's squeeze; the box side is replaced by a rectangle.
"""
import ctypes as C
import os
import sys
import time

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(1, HERE)
sys.path.insert(0, os.path.join(ROOT, "vendor", "packbody"))
import paths
from packbody.geometry import SQ2, corners, face_normals, inflation, near_pairs


def normalise(z, w, h):
    s = inflation(z)
    if not np.isfinite(s):
        return None, np.inf
    z = z.copy()
    z[:, :2] *= s
    ox, oy = corners(z)
    z[:, 0] -= (z[:, 0][:, None] + ox).min()
    z[:, 1] -= (z[:, 1][:, None] + oy).min()
    X, Y = z[:, 0][:, None] + ox, z[:, 1][:, None] + oy
    return z, float(max(X.max() - w, Y.max() - h))


def _linearise(z, f, w, h, radius):
    """Box [0, w+f] x [0, h+f]; the last variable is f."""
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
            slack = ((w if axis == 0 else h) + f - V) if upper else V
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



def squeeze(state, w, h, max_iter=150, radius=0.02, tol=1e-11, deadline=None):
    z, f = normalise(np.array(state, dtype=float), w, h)
    if z is None:
        return None, np.inf
    n = len(z)
    c = np.zeros(3 * n + 1); c[-1] = 1.0
    bounds = np.empty((3 * n + 1, 2)); bounds[:, 0] = -1.0; bounds[:, 1] = 1.0; bounds[-1] = (-4.0, 4.0)
    for _ in range(max_iter):
        if deadline is not None and time.time() > deadline:
            break
        A, b, _own = _linearise(z, f, w, h, radius)
        res = linprog(c, A_ub=A, b_ub=b / radius, bounds=bounds, method="highs", options={"time_limit": 20.0})
        if res.status != 0:
            radius *= 0.25
            if radius < 1e-11:
                break
            continue
        predicted = -res.fun * radius
        zn, fn = normalise(z + res.x[:-1].reshape(n, 3) * radius, w, h)
        if fn < f - 1e-14:
            ratio = (f - fn) / max(predicted, 1e-300)
            z, f = zn, fn
            if ratio > 0.6:
                radius = min(radius * 2.5, 0.08)
            elif ratio < 0.2:
                radius *= 0.5
        else:
            radius *= 0.2
        if radius < 1e-11 or predicted < tol:
            break
    return z, f


_H = None


def _lib():
    global _H
    if _H is None:
        h = C.CDLL(paths.binary("rectcore", shared=True))
        dp = np.ctypeslib.ndpointer(np.float64, flags="C_CONTIGUOUS")
        ip = np.ctypeslib.ndpointer(np.int32, flags="C_CONTIGUOUS")
        h.pb_hop.restype = C.c_int
        h.pb_hop.argtypes = [C.c_int, C.c_double, C.c_double, dp, C.c_uint64, C.c_int, C.c_int, C.c_double, dp,
                             C.POINTER(C.c_double), ip, ip]
        _H = h
    return _H


def hop(state, w, h, f, seed, hops, weights, iters=500, etol=1e-20):
    """Basin hopping inside [0, w+f] x [0, h+f].  Returns (state, energy)."""
    z = np.ascontiguousarray(np.array(state, dtype=float).reshape(-1))
    W = np.ascontiguousarray(weights, dtype=float)
    t = np.zeros(len(W), np.int32); v = np.zeros(len(W), np.int32)
    E = C.c_double()
    _lib().pb_hop(len(z) // 3, w + f, h + f, z, seed, hops, iters, etol, W, C.byref(E), t, v)
    return z.reshape(-1, 3), E.value
