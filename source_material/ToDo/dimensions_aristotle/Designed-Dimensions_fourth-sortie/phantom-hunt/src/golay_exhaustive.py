#!/usr/bin/env python3
"""golay_exhaustive.py -- DETERMINISTIC exhaustive audit of the Golay
certificate receiver (sortie 4: replaces the two-million-word RANDOMISED
audit cited in the study's Section 6).

Enumerates ALL 2^24 = 16,777,216 received words of the extended binary
Golay code C[24,12,8] and classifies each exactly:

  decode       the word's coset has a leader of weight <= 3 (unique
               nearest codeword; error weight <= 3 is corrected with
               certainty);
  certificate  the coset's minimum weight is 4 and the receiver hands
               back the coset's candidate list.

Everything is integer/bit arithmetic over fixed tables -- no RNG, no
hashing, no floats.  Verifies:

  A. the weight enumerator 1 + 759 w^8 + 2576 w^12 + 759 w^16 + w^24;
  B. the 2325 weight-<=3 leaders cover 9,523,200 words (56.7680%...);
  C. the remaining 1771 cosets (7,254,016 words, 43.2320%) each carry
     EXACTLY six minimum-weight candidates -- the six-way tie -- and
     6 * 1771 = C(24,4) = 10,626;
  D. the full-space counts equal the coset arithmetic
     4096*2325 + 1771*4096 = 2^24, incidence by incidence.
"""
import sys, json
import numpy as np

sys.set_int_max_str_digits(200000)

QR11 = {1, 3, 4, 5, 9}          # quadratic residues mod 11


def build_generator(direction, diag):
    G = np.zeros((12, 24), dtype=np.uint32)
    for i in range(12):
        G[i, i] = 1
    for j in range(1, 12):
        G[0, 12 + j] = 1
    for i in range(1, 12):
        G[i, 12] = 1
    S = QR11 | ({0} if diag else set())
    for i in range(1, 12):
        for j in range(1, 12):
            d = (j - i) % 11 if direction == "minus" else (i - j) % 11
            if d in S:
                G[i, 12 + j] = 1
    return G


def enumerate_code(G):
    idx = np.arange(4096, dtype=np.uint32)
    bits = ((idx[:, None] >> np.arange(12, dtype=np.uint32)[None, :]) & 1
            ).astype(np.uint32)
    Cw = np.zeros(4096, dtype=np.uint32)
    for j in range(24):
        col = G[:, j].astype(np.int64)
        par = (bits.astype(np.int64) @ col) & 1
        Cw |= par.astype(np.uint32) << j
    return Cw


def popcnt(x):
    x = np.asarray(x, dtype=np.uint64)
    lut = np.zeros(1 << 16, dtype=np.uint8)
    for i in range(1, 1 << 16):
        lut[i] = lut[i >> 1] + np.uint8(i & 1)
    return lut[x & 0xFFFF].astype(np.uint64) + \
        lut[(x >> 16) & 0xFFFF].astype(np.uint64)


def main():
    out = {"engine": "deterministic exhaustive enumeration (no RNG/hash/float)"}
    # ---- self-certifying generator pick
    G = Cw = None
    for direction in ("minus", "plus"):
        for diag in (True, False):
            Gc = build_generator(direction, diag)
            Cc = enumerate_code(Gc)
            w = popcnt(Cc)
            counts = {int(k): int((w == k).sum()) for k in
                      (0, 4, 8, 12, 16, 20, 24)}
            if counts == {0: 1, 4: 0, 8: 759, 12: 2576, 16: 759, 20: 0,
                          24: 1}:
                G, Cw = Gc, Cc
                out["generator"] = {"direction": direction, "diag": diag}
                out["weight_enumerator"] = counts
                break
        if G is not None:
            break
    assert G is not None, "no QR variant matched the weight enumerator"
    print(f"[A] generator found: {out['generator']} -- weight enumerator OK")

    # ---- syndrome table via H = [B^T | I12] (dual of G = [I | B])
    B = G[:, 12:].astype(np.uint64)
    H = np.zeros((12, 24), dtype=np.uint64)
    H[:, :12] = B.T
    H[:, 12:] = np.eye(12, dtype=np.uint64)

    # pack each column of H into a 12-bit integer: syndrome of a word =
    # XOR of the columns at its set bit positions
    hcol = []
    for j in range(24):
        v = 0
        for i in range(12):
            v |= int(H[i, j]) << i
        hcol.append(np.uint64(v))

    def syn(w):
        w = np.asarray(w, dtype=np.uint64)
        s = np.zeros(w.shape, dtype=np.uint64)
        for j in range(24):
            s ^= np.where(((w >> np.uint64(j)) & np.uint64(1)) == 1,
                          hcol[j], np.uint64(0))
        return s.astype(np.uint32)

    # leader table: syndrome -> min-weight pattern (weight <= 3 enumerated
    # exactly and deterministically)
    N = 1 << 24
    leader = np.zeros(4096, dtype=np.uint32)       # 0 = zero leader
    leader_w = np.full(4096, 255, dtype=np.uint8)
    leader_w[0] = 0
    cnt = {0: 1}
    # weight 1
    w1 = [1 << j for j in range(24)]
    # weight 2 and 3: enumerate deterministically
    w2 = []
    for a in range(24):
        for b in range(a + 1, 24):
            w2.append((1 << a) | (1 << b))
    w3 = []
    for a in range(24):
        for b in range(a + 1, 24):
            for c in range(b + 1, 24):
                w3.append((1 << a) | (1 << b) | (1 << c))
    for wt, vecs in ((1, w1), (2, w2), (3, w3)):
        s = syn(np.array(vecs, dtype=np.uint32))
        for v, sv in zip(vecs, s):
            sv = int(sv)
            if leader_w[sv] == 255:
                leader[sv] = v
                leader_w[sv] = wt
        cnt[wt] = len(vecs)
    n_decodable_cosets = int((leader_w <= 3).sum())
    n_undec = 4096 - n_decodable_cosets
    out["leader_census"] = {"weight<=1": cnt[1], "weight<=2": cnt[1] + cnt[2],
                            "weight<=3": cnt[1] + cnt[2] + cnt[3],
                            "decodable_cosets": n_decodable_cosets,
                            "undecodable_cosets": n_undec}
    print(f"[B] weight<=3 leaders: {n_decodable_cosets} cosets "
          f"(1+24+276+2024 = 2325: {n_decodable_cosets == 2325})")

    # ---- the six-way tie: every undecodable coset has EXACTLY 6 weight-4
    # members (so C(24,4) = 10626 = 6 * 1771)
    w4 = []
    for a in range(24):
        for b in range(a + 1, 24):
            for c in range(b + 1, 24):
                for d in range(c + 1, 24):
                    w4.append((1 << a) | (1 << b) | (1 << c) | (1 << d))
    s4 = syn(np.array(w4, dtype=np.uint32))
    und_mask = leader_w > 3
    tie_counts = {}
    for sv in s4:
        sv = int(sv)
        if und_mask[sv]:
            tie_counts[sv] = tie_counts.get(sv, 0) + 1
    per = sorted(set(tie_counts.values()))
    out["six_way_tie"] = {
        "undecodable_cosets": n_undec,
        "weight4_vectors": len(w4),
        "candidates_per_undecodable_coset": per,
        "identity_6x1771=C(24,4)": 6 * n_undec == len(w4) and per == [6]}
    print(f"[C] undecodable cosets: {n_undec}; weight-4 candidates per "
          f"coset: {per}; 6*{n_undec} = {6 * n_undec} = C(24,4) = {len(w4)}")

    # ---- exhaustive classification of ALL 2^24 words
    # vectorised in chunks; word w decodes iff leader_w[syn(w)] <= 3
    dec_total = 0
    cert_total = 0
    chunk = 1 << 20
    allw = np.arange(N, dtype=np.uint32)
    for lo in range(0, N, chunk):
        s = syn(allw[lo:lo + chunk])
        dec = leader_w[s] <= 3
        dec_total += int(dec.sum())
        cert_total += int((~dec).sum())
    out["exhaustive_counts"] = {
        "total_words": N,
        "decode": dec_total,
        "certificate": cert_total,
        "decode_rate": dec_total / N,
        "certificate_rate": cert_total / N,
        "matches_coset_arithmetic":
            dec_total == 2325 * 4096 and cert_total == 1771 * 4096}
    print(f"[D] exhaustive over 2^24: decode {dec_total} "
          f"({dec_total / N:.4%}), certificate {cert_total} "
          f"({cert_total / N:.4%})")
    print(f"    coset arithmetic: 2325*4096 = {2325 * 4096}, "
          f"1771*4096 = {1771 * 4096}, sum = 2^24 = {N}: "
          f"{dec_total == 2325 * 4096 and cert_total == 1771 * 4096}")

    with open("/home/z/my-project/scripts/phantom-hunt/golay_exhaustive.json",
              "w") as fh:
        json.dump(out, fh, indent=1)
    print("saved -> phantom-hunt/golay_exhaustive.json")


if __name__ == "__main__":
    main()
