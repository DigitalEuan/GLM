Designed Dimensions -- third-sortie package (frontier deepening + the conic rung)

Contents:
  Designed-Dimensions_Study.pdf     the study, updated (Section 7.4 new: the third sortie;
                                    Table 4 published-LP column corrected against CE Table 3)
  packing-study-src/                complete LaTeX source of the study
  phantom-hunt/SORTIE3_REPORT.md    the third sortie's run report (what flew, headline numbers)
  phantom-hunt/sortie3_ledger.jsonl every attempt (certified + failed) as JSON lines
  phantom-hunt/sortie3_frontier_table.csv  best certified bounds vs published CE anchors
  phantom-hunt/src/                 pipeline sources incl. ph_conic.py (the exact-rational
                                    vertex refinement rung) and sortie3_queue.py (the driver)
  phantom-hunt/certs/               exact rational certificates (sortie-2 + sortie-3)
  phantom-hunt/logs/                gate logs + sortie logs

Anchors: published CE 2003 centre-density LP bounds (Table 3):
  d=3: 0.18616, d=4: 0.13126, d=8: 0.06251, d=23: 0.71601, d=24: 1.01998.
Tripwire: no certified bound below an achieved density (0 violations).
