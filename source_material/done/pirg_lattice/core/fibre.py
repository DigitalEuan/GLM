from .pirg_core import reduce_pair

def radix_split(d):
    """d = d_B * d_perp with gcd(d_perp,B)=1 and d_B | B^inf."""
    B = 10
    dB, dperp = 1, d
    while dperp % 2 == 0:
        dperp //= 2; dB *= 2
    while dperp % 5 == 0:
        dperp //= 5; dB *= 5
    return dB, dperp

def terminates(n, d):
    return radix_split(reduce_pair(n, d)[1])[1] == 1

def orbit(n, d, B=10, kmax=None):
    """R_k = n*B^k mod d; returns (Rs, q digits, mu, lam)."""
    from .pirg_core import reduce_pair
    n, d = reduce_pair(abs(n), d)
    dB, dperp = radix_split(d)
    Rs, qs, seen, R, mu = [], [], {}, (n % d) if d else 0, None
    k = 0
    while True:
        if R in seen:
            mu = seen[R]; lam = k - mu
            return Rs, qs, mu, lam
        seen[R] = k; Rs.append(R)
        Rn = B * R % d
        qs.append((B * R) // d if d else 0)
        R = Rn; k += 1
        if kmax and k >= kmax: break
    return Rs, qs, None, None

def popcount(x): return bin(x).count('1')
