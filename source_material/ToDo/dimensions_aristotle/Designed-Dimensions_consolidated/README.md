# Designed Dimensions — Consolidated Edition (package)

The study, restructured around the commissioning brief's three intentions:
(1) explore the dimension space and whether 24 is optimal; (2) map the
dimensions landscape; (3) design the optimal dimensions system.

## Contents

- `Designed-Dimensions_Study.pdf` — the consolidated edition (55 pp):
  NEW Section 2 "The Map" (census d=1..32 + landscape figure),
  NEW Section 8.5 "The fourth sortie: the pinned contacts, swept"
  (111 exact certificates; d=4 record 0.262035; d=23 wall structural),
  rewritten abstract (three intentions), updated ledger/programme/coda,
  two transcription errata corrected in print (published d=3 anchor
  0.186140 -> 0.18616; achieved-census d=27,28,29 + d=20 record).
- `packing-study-src/` — full LaTeX source (main.tex + 11 section files +
  figs/ + cover.html). Rebuild: `tectonic main.tex`, then merge cover via
  pypdf (merge_cover.py pattern).
- `fig_map_landscape.py`, `fig12_certified.py` (corrected census) — figure
  scripts for the map and Figs 1-2.
- `golay_leech_certify.py` — the 60-check certified carrier computation
  (Section 7).
- `conjecture_attacks.py`, `attack_e_certify.py`, `phantom_sdp.py` — the
  attacks' certified computations (tile floor, Heisenberg, SDP rung).
- `phantom-hunt/` — the four-sortie pipeline:
  - `src/` — ph_core (exact rational algebra + Sturm), ph_lp (structured
    certificates), ph_lattices, ph_conic (the exact-vertex conic rung),
    sortie4_pinned.py (NEW: the pinned-contact (r,z) sweep, stage P),
    plus the sortie-1/2/3 drivers.
  - `certs/` — exact rational certificates: sortie-2 gates (d1/d2/d3/d4/d8),
    sortie-3 (frontier + H2_d23_w3_m13), sortie-4 (111 new certificates
    incl. the d=4 record P_d4_m11_b1.2_tp0.95_z1.15 = 0.262035).
  - `sortie3_ledger.jsonl`, `sortie4_ledger.jsonl`, `gate_report.md`,
    `comparison_table.csv`, `SORTIE3_REPORT.md`.

## Determinism statement

Every certified number in the study is an exact rational square root
verified by Sturm sequences over Q; floats appear only as scouts inside
the search, never in a certificate chain. No RNG, no hashing, anywhere.

## Provenance

Primary source for the classical census: Cohn & Elkies, "New upper bounds
on sphere packings I" (math/0110009), Table 3, read from the arXiv source;
cross-checked row-for-row against Conway & Sloane, SPLAG, Table 1.1.
