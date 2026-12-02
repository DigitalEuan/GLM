# Shared helpers (exploratory): extended Golay code G24 from the QR generator used in the
# Lean development (RequestProject/GLM/Golay.lean): row i = g(x) x^i + parity bit 23.
GEN = (1<<11)|(1<<9)|(1<<7)|(1<<6)|(1<<5)|(1<<1)|1
ROWS = [(GEN<<i) | (1<<23) for i in range(12)]
def encode(m):
    c=0
    for i in range(12):
        if (m>>i)&1: c^=ROWS[i]
    return c
CODE = [encode(m) for m in range(4096)]
pc = lambda x: bin(x).count("1")
OCTADS = [c for c in CODE if pc(c)==8]
assert len(OCTADS)==759
