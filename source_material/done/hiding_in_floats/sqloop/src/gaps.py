"""Which rectangles are closest to being useful?"""
import sys


def read(out):
    best = {}
    for line in open(out + "/library.txt"):
        r = line.split()
        k = (int(r[0]), int(r[1]), int(r[2])); f = float(r[3])
        src = (int(r[6]), int(r[7]), int(r[8]), int(r[9]))
        if k[0] > k[1]:
            k = (k[1], k[0], k[2]); src = (src[0], src[1] ^ 1, src[3], src[2]) if False else src; swap = True
        else:
            swap = False
        if k not in best or f < best[k][0]:
            best[k] = (f, src, swap)
    need = {}
    for line in open(out + "/need.txt"):
        r = line.split()
        k = (int(r[0]), int(r[1]), int(r[2])); u = float(r[3]); c = int(r[4])
        if k[0] > k[1]:
            k = (k[1], k[0], k[2])
        if k not in need or u > need[k][0]:
            need[k] = (u, c)
    return best, need


if __name__ == "__main__":
    best, need = read(sys.argv[1])
    rows = []
    for k, (u, c) in need.items():
        if k in best:
            rows.append((best[k][0] - u, k, best[k][0], u, c))
    rows.sort()
    for lim in (0, 0.002, 0.01, 0.03, 0.06, 0.1):
        sel = [r for r in rows if r[0] <= lim]
        print("gap <= %-5g : %5d gadget types, %4d with area <= 100, %4d with area <= 200" % (
            lim, len(sel), sum(r[1][0] * r[1][1] <= 100 for r in sel), sum(r[1][0] * r[1][1] <= 200 for r in sel)))
    small = [r for r in rows if r[1][0] * r[1][1] <= 80]
    for r in small[:25]:
        print("gap %.5f  w,h,d=%s  have f=%.5f  need f<%.5f  rows helped %d" % (r[0], r[1], r[2], r[3], r[4]))
