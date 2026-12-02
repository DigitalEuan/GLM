#!/usr/bin/env python3
"""
Dimension Projection v3 — Correct MOG Construction
====================================================
From Fields (Pless characterization):
  A 4×6 array is a Golay codeword iff:
  1. The 6 column types form a hexacode word
  2. The first row and all columns have the SAME parity

Rows labeled by GF(4) elements: {∞, 0, 1, 2} = {3, 0, 1, 2}
Columns: 0..5 (hexacode positions)

Column type extraction:
  Each column has 4 bits (rows ∞,0,1,2).
  The column "type" is a GF(4) element determined by the pattern.
  
  Key: for a weight-2 column with 1s at rows {r1, r2}:
    The hexacode symbol is determined by which pair of rows.
  
  For weight-0 or weight-4 columns: symbol = 0.

We determine the correct extraction rule by checking which rule
makes ALL 4096 Golay codewords produce valid hexacode words.
"""
from fractions import Fraction
from typing import List, Tuple, Dict, Any, Optional
import itertools
import json

# ═══════════════════════════════════════════════════════════════════════
# GF(4) arithmetic
# ═══════════════════════════════════════════════════════════════════════
GF4_ADD = [[0,1,2,3],[1,0,3,2],[2,3,0,1],[3,2,1,0]]
GF4_MUL = [[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]]
def gf4_add(a,b): return GF4_ADD[a][b]
def gf4_mul(a,b): return GF4_MUL[a][b]
def gf4_wt(v): return sum(1 for x in v if x!=0)

# ═══════════════════════════════════════════════════════════════════════
# Hexacode [6,3,4]
# ═══════════════════════════════════════════════════════════════════════
HEXA_G = [[1,0,0,1,1,1],[0,1,0,1,2,3],[0,0,1,1,3,2]]
def hexa_encode(m):
    cw=[0]*6
    for i in range(3):
        if m[i]:
            for j in range(6):
                cw[j]=gf4_add(cw[j],gf4_mul(m[i],HEXA_G[i][j]))
    return cw
def hexa_all():
    return [hexa_encode(list(m)) for m in itertools.product([0,1,2,3],repeat=3)]
HEXA_SET = set(tuple(c) for c in hexa_all())

# ═══════════════════════════════════════════════════════════════════════
# Golay code [24,12,8] — correct backbone
# ═══════════════════════════════════════════════════════════════════════
GB = [
    [0,1,1,1,1,1,1,1,1,1,1,1],
    [1,1,1,0,1,1,1,0,0,0,1,0],
    [1,1,0,1,1,1,0,0,0,1,0,1],
    [1,0,1,1,1,0,0,0,1,0,1,1],
    [1,1,1,1,0,0,0,1,0,1,1,0],
    [1,1,1,0,0,0,1,0,1,1,0,1],
    [1,1,0,0,0,1,0,1,1,0,1,1],
    [1,0,0,0,1,0,1,1,0,1,1,1],
    [1,0,0,1,0,1,1,0,1,1,1,0],
    [1,0,1,0,1,1,0,1,1,1,0,0],
    [1,1,0,1,1,0,1,1,1,0,0,0],
    [1,0,1,1,0,1,1,1,0,0,0,1],
]
GG = [[1 if j==i else 0 for j in range(12)]+GB[i] for i in range(12)]
def golay_encode(m):
    out=[0]*24
    for i in range(12):
        if m[i]:
            for j in range(24): out[j]^=GG[i][j]
    return out
def golay_all():
    return [golay_encode(list(m)) for m in itertools.product([0,1],repeat=12)]

# ═══════════════════════════════════════════════════════════════════════
# MOG: 4 rows × 6 columns
# Row 0 = ∞, Row 1 = 0, Row 2 = 1, Row 3 = 2  (GF(4) labels)
# ═══════════════════════════════════════════════════════════════════════
def mog_grid(v):
    """Convert 24-bit vector to 4×6 grid. grid[row][col]."""
    return [v[row*6:(row+1)*6] for row in range(4)]

def column_weight(grid, col):
    return sum(grid[row][col] for row in range(4))

def column_pattern(grid, col):
    """Which rows have 1 in this column."""
    return tuple(row for row in range(4) if grid[row][col] == 1)

# ═══════════════════════════════════════════════════════════════════════
# Try different column-type extraction rules
# ═══════════════════════════════════════════════════════════════════════
# The 6 possible weight-2 row pairs from {0,1,2,3}:
# (0,1), (0,2), (0,3), (1,2), (1,3), (2,3)
# We need to assign 3 of these to {1, ω, ω²} and the other 3
# to {0} or some complement.
#
# For weight-0 (0000) and weight-4 (1111): symbol = 0
# For weight-2: symbol depends on which pair of rows.

# All possible assignments of 3 pairs to {1,2,3} (non-zero GF(4)):
PAIRS = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]

def try_extraction_rule(grid, pair_to_gf4):
    """
    Extract a 6-symbol GF(4) word from a 4×6 grid.
    pair_to_gf4: dict mapping row-pair → GF(4) element
    """
    word = []
    for col in range(6):
        cw = column_weight(grid, col)
        if cw == 0 or cw == 4:
            word.append(0)
        elif cw == 2:
            pair = column_pattern(grid, col)
            if pair in pair_to_gf4:
                word.append(pair_to_gf4[pair])
            else:
                return None  # invalid pair
        else:
            return None  # odd weight
    return word

# ═══════════════════════════════════════════════════════════════════════
# Find the correct extraction rule
# ═══════════════════════════════════════════════════════════════════════
print("="*72)
print("FINDING THE CORRECT MOG EXTRACTION RULE")
print("="*72)

g_cws = golay_all()
h_cws = hexa_all()

# Filter to even-column-weight codewords
even_parity_cws = []
for c in g_cws:
    grid = mog_grid(c)
    if all(column_weight(grid, col) % 2 == 0 for col in range(6)):
        even_parity_cws.append(c)

print(f"Total Golay codewords: {len(g_cws)}")
print(f"Even-column-parity codewords: {len(even_parity_cws)}")

# For each even-parity codeword, compute the column patterns
# Then find which assignment of pairs → GF(4) makes all of them hexacode words

# First, collect all column patterns across even-parity codewords
all_patterns = set()
for c in even_parity_cws:
    grid = mog_grid(c)
    for col in range(6):
        pat = column_pattern(grid, col)
        all_patterns.add(pat)

print(f"Column patterns in even-parity codewords: {sorted(all_patterns)}")

# Now try all possible assignments of 3 pairs to {1,2,3}
# There are C(6,3) * 3! = 20 * 6 = 120 possible assignments
from itertools import permutations, combinations

best_rule = None
best_score = 0

for chosen_pairs in combinations(PAIRS, 3):
    remaining = [p for p in PAIRS if p not in chosen_pairs]
    for perm in permutations([1,2,3]):
        pair_to_gf4 = {}
        for i, pair in enumerate(chosen_pairs):
            pair_to_gf4[pair] = perm[i]
        # The remaining 3 pairs get the "complement" mapping
        # For now, try: remaining pairs map to the same GF(4) elements
        # (since weight-4 columns = complement of weight-0 columns)
        # Actually, for weight-2 columns that are NOT in chosen_pairs,
        # they should still produce valid GF(4) elements.
        # Let me try: remaining pairs also map to some GF(4) element.
        # There are 3! = 6 ways to assign the remaining 3 pairs to {1,2,3}
        for perm2 in permutations([1,2,3]):
            full_map = dict(pair_to_gf4)
            for i, pair in enumerate(remaining):
                full_map[pair] = perm2[i]
            
            # Test: extract hexacode words from all even-parity codewords
            n_valid = 0
            n_hexacode = 0
            for c in even_parity_cws:
                grid = mog_grid(c)
                word = try_extraction_rule(grid, full_map)
                if word is not None:
                    n_valid += 1
                    if tuple(word) in HEXA_SET:
                        n_hexacode += 1
            
            score = n_hexacode
            if score > best_score:
                best_score = score
                best_rule = full_map
                print(f"  New best: {n_hexacode}/{len(even_parity_cws)} hexacode words, "
                      f"rule: {full_map}")

print(f"\nBest extraction rule: {best_rule}")
print(f"Hexacode words found: {best_score}/{len(even_parity_cws)}")

# If best_score < len(even_parity_cws), try a different approach:
# Maybe the rule isn't just about row pairs, but about specific row combinations
# involving the parity condition.

# Let me also check: for the best rule, how many unique hexacode words are found?
if best_rule:
    hexa_words_found = set()
    for c in even_parity_cws:
        grid = mog_grid(c)
        word = try_extraction_rule(grid, best_rule)
        if word is not None:
            hexa_words_found.add(tuple(word))
    print(f"Unique hexacode words found: {len(hexa_words_found)}")
    print(f"All 64 hexacode words present: {len(hexa_words_found) == 64}")
    
    # Weight distribution of found hexacode words
    found_we = {}
    for w in hexa_words_found:
        wt = gf4_wt(list(w))
        found_we[wt] = found_we.get(wt, 0) + 1
    print(f"Found hexacode weight distribution: {dict(sorted(found_we.items()))}")

# ═══════════════════════════════════════════════════════════════════════
# If the simple pair mapping doesn't work perfectly, try the
# "parity-corrected" extraction: the hexacode symbol depends on
# both the column pattern AND the parity of the first row.
# ═══════════════════════════════════════════════════════════════════════
print(f"\n{'='*72}")
print("TRYING PARITY-CORRECTED EXTRACTION")
print("="*72)

# The Fields description says: "the first row and all columns have the same parity"
# This means:
#   (first_row_parity) == (column_0_parity) == (column_1_parity) == ... == (column_5_parity)
# Where "parity" = sum mod 2.
#
# For a valid Golay codeword in the MOG:
#   - If first row has even parity: all columns have even parity (0,2,4)
#   - If first row has odd parity: all columns have odd parity (1,3)
#
# The even-parity case is what we've been testing.
# The odd-parity case: columns have weight 1 or 3.
#   Weight-1: exactly one row has 1 → the row label IS the GF(4) element
#   Weight-3: exactly one row has 0 → the missing row determines the element

# So for odd-parity columns:
#   Weight 1 at row r: symbol = r (where ∞=3, 0=0, 1=1, 2=2)
#   Weight 3, missing row r: symbol = r (complement rule)

# Let me check: are there Golay codewords with odd column parity?
odd_parity_cws = []
for c in g_cws:
    grid = mog_grid(c)
    if all(column_weight(grid, col) % 2 == 1 for col in range(6)):
        odd_parity_cws.append(c)

print(f"Odd-column-parity codewords: {len(odd_parity_cws)}")

# For odd-parity columns, the extraction is simpler:
# Each column has exactly 1 or 3 ones.
# If weight 1: the row with 1 IS the GF(4) element
# If weight 3: the row with 0 IS the GF(4) element (complement)

def extract_odd_parity(grid):
    """Extract hexacode word from odd-parity grid."""
    word = []
    for col in range(6):
        cw = column_weight(grid, col)
        if cw == 1:
            # The row with 1 is the symbol
            row = [r for r in range(4) if grid[r][col] == 1][0]
            word.append(row)  # ∞=3, 0=0, 1=1, 2=2
        elif cw == 3:
            # The row with 0 is the symbol
            row = [r for r in range(4) if grid[r][col] == 0][0]
            word.append(row)
        else:
            return None
    return word

# Test odd-parity extraction
odd_hexa_count = 0
odd_hexa_words = set()
for c in odd_parity_cws:
    grid = mog_grid(c)
    word = extract_odd_parity(grid)
    if word is not None and tuple(word) in HEXA_SET:
        odd_hexa_count += 1
        odd_hexa_words.add(tuple(word))

print(f"Odd-parity codewords mapping to hexacode: {odd_hexa_count}/{len(odd_parity_cws)}")
print(f"Unique hexacode words from odd-parity: {len(odd_hexa_words)}")

# Now try even-parity with the rule:
# Weight 0: symbol = 0
# Weight 4: symbol = 0 (complement of weight 0)
# Weight 2: symbol = the row with the SMALLER index that has 1
#   (this is one possible rule; let's see if it works)

def extract_even_parity_v1(grid):
    """Even-parity extraction: weight-2 → smaller row index."""
    word = []
    for col in range(6):
        cw = column_weight(grid, col)
        if cw == 0 or cw == 4:
            word.append(0)
        elif cw == 2:
            rows = [r for r in range(4) if grid[r][col] == 1]
            word.append(min(rows))  # smaller row index
        else:
            return None
    return word

# Test
even_hexa_v1 = 0
even_hexa_words_v1 = set()
for c in even_parity_cws:
    grid = mog_grid(c)
    word = extract_even_parity_v1(grid)
    if word is not None and tuple(word) in HEXA_SET:
        even_hexa_v1 += 1
        even_hexa_words_v1.add(tuple(word))

print(f"\nEven-parity v1 (min row): {even_hexa_v1}/{len(even_parity_cws)} hexacode")
print(f"Unique hexacode words: {len(even_hexa_words_v1)}")

# Try: weight-2 → GF(4) element based on the XOR of the two row indices
def extract_even_parity_v2(grid):
    """Even-parity extraction: weight-2 → XOR of row indices."""
    word = []
    for col in range(6):
        cw = column_weight(grid, col)
        if cw == 0 or cw == 4:
            word.append(0)
        elif cw == 2:
            rows = [r for r in range(4) if grid[r][col] == 1]
            # XOR the two row indices (in GF(4) sense)
            symbol = gf4_add(rows[0], rows[1])
            word.append(symbol)
        else:
            return None
    return word

even_hexa_v2 = 0
even_hexa_words_v2 = set()
for c in even_parity_cws:
    grid = mog_grid(c)
    word = extract_even_parity_v2(grid)
    if word is not None and tuple(word) in HEXA_SET:
        even_hexa_v2 += 1
        even_hexa_words_v2.add(tuple(word))

print(f"Even-parity v2 (XOR rows): {even_hexa_v2}/{len(even_parity_cws)} hexacode")
print(f"Unique hexacode words: {len(even_hexa_words_v2)}")

# Try: weight-2 → look at which specific pair it is
# The 6 pairs from {0,1,2,3} need to map to {0,1,2,3} somehow
# Let me try the "natural" mapping where the pair determines the symbol
# via the GF(4) multiplication table

# Actually, let me try a completely different approach:
# For each even-parity codeword, look at the FIRST ROW (row ∞ = row 0 in our indexing)
# The first row has 6 bits. If we interpret these as a binary vector,
# maybe the hexacode word is derived from the first row plus some correction.

# Let me check: what are the first-row patterns for even-parity codewords?
first_row_patterns = set()
for c in even_parity_cws:
    grid = mog_grid(c)
    first_row = tuple(grid[0])
    first_row_patterns.add(first_row)

print(f"\nUnique first-row patterns in even-parity codewords: {len(first_row_patterns)}")

# For each first-row pattern, how many even-parity codewords share it?
from collections import Counter
first_row_counter = Counter()
for c in even_parity_cws:
    grid = mog_grid(c)
    first_row = tuple(grid[0])
    first_row_counter[first_row] += 1

print(f"Most common first-row patterns:")
for pattern, count in first_row_counter.most_common(10):
    print(f"  {pattern} (wt={sum(pattern)}): {count} codewords")

# ═══════════════════════════════════════════════════════════════════════
# THE KEY INSIGHT: The hexacode word is NOT extracted from column patterns.
# It's the OTHER WAY: the hexacode word DETERMINES the column patterns.
#
# For each hexacode word h = (h₀,...,h₅), we construct a 4×6 grid where:
#   - Column c has a specific pattern determined by h_c
#   - The parity condition constrains the overall grid
#
# Let me find the CONSTRUCTION rule (hexacode → Golay) instead of
# the extraction rule (Golay → hexacode).
# ═══════════════════════════════════════════════════════════════════════
print(f"\n{'='*72}")
print("CONSTRUCTION: Hexacode → Golay (the correct direction)")
print("="*72)

# For each hexacode word h, we want to find ALL Golay codewords c
# such that extracting the hexacode from c gives h.
# 
# The construction: given h, build a 4×6 grid where:
#   For each column c:
#     - If h_c = 0: column has even parity (0 or 2 or 4 ones)
#     - If h_c ≠ 0: column has a specific pattern based on h_c
#
# The simplest construction (from the weight scaling golay_wt = hexa_wt × 2):
#   For h_c ≠ 0: column has exactly 2 ones, placed at rows {∞, h_c}
#     (i.e., row 0 and row h_c are 1, others are 0)
#   For h_c = 0: column has 0 ones (all zeros)
#
# This gives: total weight = 2 × (number of non-zero hexacode symbols)
#            = 2 × hexa_wt = golay_wt (confirmed!)

# Let me verify this construction
def construct_golay_from_hexacode(h_word):
    """Construct a 4×6 grid from a hexacode word.
    
    Rule: for h_c ≠ 0, put 1s at rows {0, h_c} (row 0 = ∞).
    For h_c = 0, put 0s everywhere.
    """
    grid = [[0]*6 for _ in range(4)]
    for col in range(6):
        h = h_word[col]
        if h != 0:
            grid[0][col] = 1  # row ∞
            grid[h][col] = 1  # row h_c
    return grid

def grid_to_bits(grid):
    bits = []
    for row in range(4):
        bits.extend(grid[row])
    return bits

# Test: do all 64 hexacode words produce Golay codewords?
g_set = set(tuple(c) for c in g_cws)
n_golay = 0
n_not_golay = 0
constructed_cws = []
for h in h_cws:
    grid = construct_golay_from_hexacode(h)
    bits = grid_to_bits(grid)
    if tuple(bits) in g_set:
        n_golay += 1
        constructed_cws.append(bits)
    else:
        n_not_golay += 1

print(f"Construction test: {n_golay}/64 produce Golay codewords")
print(f"Not Golay: {n_not_golay}")

if n_golay > 0:
    # Weight distribution of constructed codewords
    cw_we = {}
    for c in constructed_cws:
        w = sum(c)
        cw_we[w] = cw_we.get(w, 0) + 1
    print(f"Weight distribution: {dict(sorted(cw_we.items()))}")

# The construction might need a parity adjustment.
# For even-parity codewords, the first row must have the same parity as the columns.
# Let me check: does the constructed grid have the right parity?

print(f"\nParity analysis of constructed grids:")
for h in h_cws[:10]:
    grid = construct_golay_from_hexacode(h)
    col_parities = [column_weight(grid, col) % 2 for col in range(6)]
    row0_parity = sum(grid[0]) % 2
    print(f"  h={h}: col_parities={col_parities}, row0_parity={row0_parity}, "
          f"all_same={len(set(col_parities + [row0_parity])) == 1}")

# The parity condition says: row 0 parity == all column parities.
# For our construction: column c has weight 0 or 2, so all columns have even parity.
# Row 0 has weight = number of non-zero hexacode symbols = hexa_wt.
# So row 0 parity = hexa_wt mod 2.
# For this to match (all even): hexa_wt must be even.
# The hexacode has weights 0, 4, 6 — all even! ✓
# So the parity condition is automatically satisfied.

# But some constructed grids might not be Golay codewords because
# the specific bit placement doesn't match the Golay code's generator matrix.
# The issue: our construction places 1s at rows {0, h_c}, but the actual
# Golay code might use a different row assignment.

# Let me check: for the 64 hexacode words, how many produce Golay codewords
# with the construction "1s at rows {0, h_c}"?

# Also try: "1s at rows {h_c, (h_c+1) mod 4}" and other variants
print(f"\nTrying different row-pair assignments:")
for offset in range(4):
    n_ok = 0
    for h in h_cws:
        grid = [[0]*6 for _ in range(4)]
        for col in range(6):
            hc = h[col]
            if hc != 0:
                r1 = (hc + offset) % 4
                r2 = hc
                grid[r1][col] = 1
                grid[r2][col] = 1
        bits = grid_to_bits(grid)
        if tuple(bits) in g_set:
            n_ok += 1
    print(f"  offset={offset}: {n_ok}/64 produce Golay codewords")

# Try all possible "anchor row" choices
print(f"\nTrying all anchor-row assignments:")
for anchor in range(4):
    n_ok = 0
    for h in h_cws:
        grid = [[0]*6 for _ in range(4)]
        for col in range(6):
            hc = h[col]
            if hc != 0:
                grid[anchor][col] = 1
                grid[hc][col] = 1
        bits = grid_to_bits(grid)
        if tuple(bits) in g_set:
            n_ok += 1
    print(f"  anchor_row={anchor} (∞={3-anchor}): {n_ok}/64 produce Golay codewords")

# Try: the hexacode symbol determines the column, and the column pattern
# is determined by the symbol's position in a fixed permutation
print(f"\nTrying permutation-based column patterns:")
# The 6 possible weight-2 row pairs
PAIRS = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
# Try each permutation of assigning pairs to hexacode symbols
from itertools import permutations
best_n = 0
best_perm = None
for perm in permutations(range(6)):
    pair_map = {i+1: PAIRS[perm[i]] for i in range(3)}  # map 1,2,3 → pairs
    # Also need to handle the complement pairs for weight-4 columns
    n_ok = 0
    for h in h_cws:
        grid = [[0]*6 for _ in range(4)]
        for col in range(6):
            hc = h[col]
            if hc == 0:
                continue  # weight 0
            if hc in pair_map:
                r1, r2 = pair_map[hc]
                grid[r1][col] = 1
                grid[r2][col] = 1
        bits = grid_to_bits(grid)
        if tuple(bits) in g_set:
            n_ok += 1
    if n_ok > best_n:
        best_n = n_ok
        best_perm = perm
        print(f"  perm={perm}: {n_ok}/64 Golay codewords")

print(f"\nBest permutation: {best_perm} → {best_n}/64 Golay codewords")
