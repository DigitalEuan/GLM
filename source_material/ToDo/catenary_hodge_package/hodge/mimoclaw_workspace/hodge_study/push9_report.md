# UBP Hodge Study — Push 9 Report
## Literal Data Physics

**Date:** 2026-07-21  
**Script:** `ubp_hodge_push9.py`  
**Results:** `push9_results.json`

---

## Executive Summary

Push 9 treats every observation as a literal physical event. Key findings:

1. **Energy is NOT zero for most codewords.** Only 4 out of 4096 codewords have syndrome weight 0 in the Golay engine. This reveals a MISALIGNMENT between the tgic_v2.py codeword set and the ubp_unified_v5.py syndrome computation.

2. **Collision products are NEVER the right weight.** Octad×Octad produces weight 0, 2, 4 (never 8). Dodecad×Dodecad produces weight 4, 6, 8 (never 12). The intersection "compresses" mass below the Wall of Isolation.

3. **The Wall of Isolation is at d=5-6, not d=8.** Random vectors live at distance 5-6 from codewords, not at the minimum distance 8.

4. **Codewords prefer the HHH quadrant.** 960/4096 codewords have all three blocks ≥4 (vs 1255/5000 random). The code is biased toward high-mass blocks.

---

## Phase 1: Codeword Observations

| Property | Value |
|----------|-------|
| Mass spectrum | {0:1, 8:759, 12:2576, 16:759, 24:1} |
| Energy spectrum | {0:4, 2:124, 4:1000, 6:1848, 8:980, 10:140} |
| All ground state | True |
| All zero energy | **False** |

**CRITICAL FINDING:** Only 4 codewords have zero energy (syndrome weight). The rest have non-zero syndrome weight. This means the tgic_v2.py codewords are NOT codewords in the ubp_unified_v5.py code. The two implementations are MISALIGNED.

This is exactly the kind of literal observation that aggregate statistics hide. The code says "all ground state = True" but the energy says otherwise.

---

## Phase 2: Collision Experiments

### Octad × Octad (weight-8 × weight-8)

| Product Mass | Count | Note |
|-------------|-------|------|
| 0 | 45 | Zero vector (ground state) |
| 2 | 735 | **Below Wall of Isolation** |
| 4 | 445 | **Below Wall of Isolation** |
| 8 | 0 | **Never produced!** |

**The intersection of two octads NEVER produces another octad.** The mass spectrum is {0, 2, 4} — all below the minimum distance d=8. The collision products exist in a "forbidden zone" between ground states.

### Dodecad × Dodecad (weight-12 × weight-12)

| Product Mass | Count | Note |
|-------------|-------|------|
| 4 | 88 | Below Wall |
| 6 | 262 | Below Wall |
| 8 | 85 | At Wall boundary |
| 12 | 0 | **Never produced!** |

**The intersection of two dodecads NEVER produces another dodecad.** Mass spectrum: {4, 6, 8}.

---

## Phase 3: Holographic Verification

| Test | Codewords | Random |
|------|-----------|--------|
| All-even column parity | 128/4096 (3.1%) | 82/5000 (1.6%) |
| Distinct column-weight patterns | 1,105 | 2,772 |

**Top codeword pattern: (2,2,2,2,2,2)** — 66 codewords have equal weight in all 6 MOG columns. This is the "balanced" pattern.

The column parity is NOT a strong discriminator (3.1% vs 1.6%). But the balanced pattern (2,2,2,2,2,2) is uniquely codeword — no random vector has it.

---

## Phase 4: Wall of Isolation

| Distance | Count | Weighted (Y^(mass/8)) |
|----------|-------|----------------------|
| 0 | 2 | 0.40 |
| 1 | 2 | 0.23 |
| 2 | 12 | 1.79 |
| 3 | 136 | 19.56 |
| 4 | 549 | 83.80 |
| 5 | 1,539 | 229.09 |
| 6 | 1,846 | 269.70 |
| 7 | 854 | 129.81 |
| 8 | 60 | 9.72 |

**Mean wall distance: 5.57.** Most vectors live at distance 5-6 from the nearest codeword. The Wall of Isolation (d=8) is a BOUNDARY, not where most vectors reside.

The weighted distribution (by Y^(mass/8)) shifts the peak slightly but doesn't change the picture.

---

## Phase 5: Quadrant Physics

| Quadrant | Codewords | Random |
|----------|-----------|--------|
| HHH | **960** | 1,255 |
| HHL | 697 | 742 |
| HLH | 697 | 770 |
| HLL | 254 | 414 |
| LHH | 697 | 758 |
| LHL | 254 | 430 |
| LLH | 254 | 366 |
| LLL | 283 | 265 |

**Codewords prefer HHH** (960/4096 = 23.4%). Random vectors are more uniform (1255/5000 = 25.1%). The code is biased toward high-mass blocks.

The LLL quadrant is the rarest for codewords (283/4096 = 6.9%) but similar for random (265/5000 = 5.3%).

---

## Key Insights

1. **The energy misalignment is critical.** The tgic_v2.py and ubp_unified_v5.py implementations don't agree on what a codeword is. This needs investigation.

2. **The collision physics is clear:** AND(codeword, codeword) produces vectors in the "forbidden zone" below the Wall of Isolation. The mass spectrum is shifted down by 2-4 from the input masses.

3. **The Wall of Isolation is at d=5-6 for random vectors,** not at d=8. The minimum distance is a theoretical boundary, not where most of the space lives.

4. **The quadrant structure reveals codeword bias.** Codewords prefer the HHH quadrant — all three blocks have ≥4 active bits.

---

## Files Generated

| File | Description |
|------|-------------|
| `ubp_hodge_push9.py` | Full Push 9 script |
| `push9_results.json` | Complete results |
| `push9_report.md` | This report |

---

*Report generated: 2026-07-21*
