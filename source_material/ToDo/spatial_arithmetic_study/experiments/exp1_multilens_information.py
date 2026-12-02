"""
EXPERIMENT 1 — Can relationships between bits carry MORE distinguishable
information than the raw bit values themselves?

Method: exhaustive enumeration (no sampling, no approximation) over all
2^N states of an N-bit register (N=8, 256 states — small enough to check
every single state exactly, so there is no statistical noise in this part).

We define four different "lenses" (interpretation functions) over the
SAME underlying 8 bits:

  L1  RAW        - the 8 bits read directly as a value (baseline).
  L2  ADJACENCY  - the bits are placed on a ring (position 0..7, wrapping),
                   and we look at which ADJACENT PAIRS of positions have
                   equal value. This is a genuine relational read: it
                   depends on relationships between neighbouring bits,
                   not on any single bit's value in isolation.
  L3  XOR-CHAIN   - the sequence of pairwise XORs between consecutive bits
                   (b0^b1, b1^b2, ..., b6^b7) - a classic "differential"
                   relational encoding (this is literally Gray-code logic
                   run in reverse).
  L4  GRAPH-DEGREE - build a graph where two bit-positions are connected
                   if their values are equal AND they are within distance
                   2 on the ring; the lens output is the degree sequence
                   of that graph.

For each lens we compute, over all 256 states:
  (a) how many distinct outputs the lens produces (its own "alphabet size"),
  (b) the Shannon entropy of the lens output under a uniform distribution
      over the 256 underlying states,
  (c) the mutual information I(STATE ; LENS_OUTPUT).

Then the key test: does the JOINT of all four lenses together tell us
MORE about the state than the 8 raw bits do? By basic information theory
it cannot (entropy of a deterministic function of X can never exceed
H(X)), but we verify this numerically rather than asserting it, and we
show exactly how much of the 8 bits of entropy each relational lens
recovers on its own — this quantifies how much "extra" descriptive
structure relationships add without violating conservation of
information.

NOTE ON FLOATS: entropy requires log2, which cannot be done exactly in
Fraction arithmetic. Floats are used ONLY for the log2 step, flagged here
explicitly, consistent with the "avoid floats unless necessary" rule.
"""
import itertools
import math
from collections import Counter

N = 8
STATES = list(itertools.product([0, 1], repeat=N))
assert len(STATES) == 256

def H(counter, total):
    """Shannon entropy in bits, exact counts, log2 float step flagged."""
    ent = 0.0
    for c in counter.values():
        p = c / total
        ent -= p * math.log2(p)
    return ent

def lens_raw(bits):
    return bits  # identity

def lens_adjacency(bits):
    # ring of 8 positions, look at which ADJACENT pairs are equal
    return tuple(1 if bits[i] == bits[(i + 1) % N] else 0 for i in range(N))

def lens_xor_chain(bits):
    return tuple(bits[i] ^ bits[i + 1] for i in range(N - 1))

def lens_graph_degree(bits):
    # edge (i,j) exists if bits[i]==bits[j] and ring-distance <=2, i != j
    deg = [0] * N
    for i in range(N):
        for j in range(N):
            if i == j:
                continue
            d = min((i - j) % N, (j - i) % N)
            if d <= 2 and bits[i] == bits[j]:
                deg[i] += 1
    return tuple(deg)

lenses = {
    "L1_RAW": lens_raw,
    "L2_ADJACENCY": lens_adjacency,
    "L3_XOR_CHAIN": lens_xor_chain,
    "L4_GRAPH_DEGREE": lens_graph_degree,
}

total = len(STATES)
H_X = math.log2(total)  # entropy of uniform source over 256 states = 8 bits exactly

print(f"Source: uniform over {total} states, H(X) = {H_X:.6f} bits (exact: log2(256)=8)\n")

results = {}
for name, fn in lenses.items():
    outputs = [fn(s) for s in STATES]
    counter = Counter(outputs)
    alphabet_size = len(counter)
    H_Y = H(counter, total)  # entropy of the lens output
    # mutual information I(X;Y) where Y is a deterministic function of X:
    # I(X;Y) = H(Y) - H(Y|X) = H(Y) - 0 = H(Y)  (since Y is deterministic given X)
    I_XY = H_Y
    results[name] = (alphabet_size, H_Y, I_XY)
    print(f"{name:16s}: distinct outputs = {alphabet_size:3d}/256, "
          f"H(lens output) = {H_Y:.4f} bits, I(state;lens) = {I_XY:.4f} bits "
          f"({I_XY/H_X*100:.1f}% of source entropy)")

print()
print("Joint of ALL FOUR lenses together:")
joint_outputs = [(lens_raw(s), lens_adjacency(s), lens_xor_chain(s), lens_graph_degree(s)) for s in STATES]
joint_counter = Counter(joint_outputs)
H_joint = H(joint_counter, total)
print(f"  distinct joint outputs = {len(joint_counter)}/256, H(joint) = {H_joint:.6f} bits")
print(f"  H(joint) vs H(X) = {H_X:.6f} bits  -> joint recovers "
      f"{'ALL' if abs(H_joint - H_X) < 1e-9 else 'NOT all'} of the source entropy, "
      f"and NEVER exceeds it (H_joint <= H_X = {H_joint <= H_X + 1e-9})")

print()
print("Relational-only lenses (excluding L1_RAW) jointly:")
rel_only = [(lens_adjacency(s), lens_xor_chain(s), lens_graph_degree(s)) for s in STATES]
rel_counter = Counter(rel_only)
H_rel = H(rel_counter, total)
print(f"  distinct joint outputs = {len(rel_counter)}/256, H(relational-only joint) = {H_rel:.6f} bits")
print(f"  -> the three RELATIONAL lenses together, with the raw values HIDDEN, "
      f"recover {H_rel:.4f} of {H_X:.4f} bits ({H_rel/H_X*100:.1f}%)")
