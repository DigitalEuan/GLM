"""
EXPERIMENT 2 — Can bit-relationships actually DO computation, not just
store information?

We implement a genuine N-input MAJORITY function and a full-adder's carry
bit two completely different ways:

  METHOD A (conventional / value-based): sum the bit VALUES directly,
           compare to N/2. This is what every real computer does.

  METHOD B (relational / graph-based): never sum values. Instead, build
           the EQUALITY GRAPH over the N bits -- an edge (i,j) exists iff
           bit_i == bit_j. Compute each node's degree in this graph
           (how many other bits it agrees with). The correct output value
           is the value carried by any node whose degree >= N/2 (i.e. the
           node that "wins" the relationship graph). No arithmetic sum of
           bit values is ever computed in Method B -- only pairwise
           relationship checks and degree counts.

We verify Method B is IDENTICAL to Method A over EVERY possible input
combination (full exhaustive truth table, not sampling) for several N,
then measure real operation counts and wall-clock time for both methods
as N grows, including full-adder carry (N=3) and larger majority-vote
gates (N=5,7,9,11,15,21) that show up in real fault-tolerant/voting logic.
"""
import itertools
import time

def majority_value_based(bits):
    """METHOD A: conventional sum-and-compare."""
    ops = 0
    total = 0
    for b in bits:
        total += b
        ops += 1  # one addition per bit
    ops += 1  # final comparison
    return (1 if total > len(bits) / 2 else 0), ops

def majority_relational(bits):
    """METHOD B: pure relationship computation - equality graph + degree vote.
    No sum of values is ever computed."""
    n = len(bits)
    degree = [0] * n
    ops = 0
    for i in range(n):
        for j in range(i + 1, n):
            ops += 1  # one relationship check (equality test), not a value read
            if bits[i] == bits[j]:
                degree[i] += 1
                degree[j] += 1
    # winner = any node whose relational degree covers a majority of the OTHER nodes
    threshold = (n - 1) / 2
    for i in range(n):
        ops += 1  # degree comparison
        if degree[i] >= threshold:
            return bits[i], ops
    raise RuntimeError("no majority node found - should be impossible for odd n")

def fulladder_carry_relational(a, b, c):
    val, ops = majority_relational([a, b, c])
    return val, ops

def fulladder_carry_value(a, b, c):
    val, ops = majority_value_based([a, b, c])
    return val, ops

print("=== Exhaustive correctness check: full-adder CARRY bit, all 8 inputs ===")
all_match = True
for a, b, c in itertools.product([0, 1], repeat=3):
    va, opsA = fulladder_carry_value(a, b, c)
    vb, opsB = fulladder_carry_relational(a, b, c)
    match = (va == vb)
    all_match &= match
    print(f"  a={a} b={b} c={c} -> value-based carry={va} (ops={opsA})  "
          f"relational carry={vb} (ops={opsB})  match={match}")
print(f"ALL 8 CASES MATCH: {all_match}\n")

print("=== Exhaustive correctness check: N-input MAJORITY, all 2^N inputs, odd N ===")
for n in [3, 5, 7, 9, 11]:
    mismatches = 0
    total_opsA = 0
    total_opsB = 0
    count = 0
    for bits in itertools.product([0, 1], repeat=n):
        va, opsA = majority_value_based(list(bits))
        vb, opsB = majority_relational(list(bits))
        total_opsA += opsA
        total_opsB += opsB
        count += 1
        if va != vb:
            mismatches += 1
    print(f"  N={n:2d}: {count} inputs tested, mismatches={mismatches}, "
          f"avg ops value-based={total_opsA/count:.1f}, avg ops relational={total_opsB/count:.1f}, "
          f"ratio(relational/value)={ (total_opsB/count) / (total_opsA/count):.2f}x")

print()
print("=== Wall-clock timing on larger N (real measured time, not estimated) ===")
for n in [11, 15, 19, 21]:
    inputs = list(itertools.product([0, 1], repeat=n))
    t0 = time.perf_counter()
    for bits in inputs:
        majority_value_based(list(bits))
    t1 = time.perf_counter()
    for bits in inputs:
        majority_relational(list(bits))
    t2 = time.perf_counter()
    n_inputs = len(inputs)
    print(f"  N={n:2d}: {n_inputs} inputs | value-based total={1000*(t1-t0):.2f} ms "
          f"({1e6*(t1-t0)/n_inputs:.3f} us/call) | "
          f"relational total={1000*(t2-t1):.2f} ms ({1e6*(t2-t1)/n_inputs:.3f} us/call) | "
          f"relational is {(t2-t1)/(t1-t0):.1f}x the value-based time")
