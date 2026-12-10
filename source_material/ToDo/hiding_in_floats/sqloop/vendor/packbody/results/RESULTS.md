# Measured results (4 December 2026)

Machine: a 2-core Linux cloud container. Table used: `GLM/source_material/ToDo/squares_in_squares` at commit 35f8e74, score 22.208484395.

## 1. Blind rediscovery

Empty memory, 1 worker, seed 1, 6 minute cap per n. The table is used only to stop the clock (within 2e-7 of its side).

| n | table side | found | gap | seconds to table side |
|---:|---:|---:|---:|---:|
| 5 | 2.707106782 | 2.707106781 | -1.3e-09 | 0.7 |
| 10 | 3.707106783 | 3.707106781 | -1.5e-09 | 0.6 |
| 11 | 3.877083592 | 3.877083590 | -1.5e-09 | 1.1 |
| 17 | 4.675530095 | 4.675530094 | -1.6e-09 | 5.7 |
| 18 | 4.822875657 | 4.822875656 | -1.6e-09 | 2.7 |
| 19 | 4.885618085 | 4.885618083 | -1.6e-09 | 5.2 |
| 26 | 5.621320345 | 5.621320344 | -1.6e-09 | 4.6 |
| 27 | 5.707106783 | 5.707106781 | -1.6e-09 | 9.0 |
| 28 | 5.824444618 | 5.824444617 | -1.7e-09 | 35.5 |
| 29 | 5.933833464 | 5.933833463 | -1.7e-09 | 23.2 |
| 37 | 6.598619611 | 6.598619611 | +1.3e-10 | 21.4 |
| 39 | 6.810722085 | 6.810722083 | -1.7e-09 | 74.3 |
| 40 | 6.828427126 | 6.846667193 | +1.8e-02 | not reached |
| 41 | 6.926693096 | 6.953905811 | +2.7e-02 | not reached |

Negative gaps of about -1.7e-9 are the table's deliberate render clearance, not improvements.
An earlier run of the same benchmark (before a precision fix in the LP step) reached n = 41 after 318 s and also missed n = 40: n = 41 is luck-dependent at this budget.
Certificates: `blind_certificates/`; in the repository format: `blind_galois.json` (all verified by its `scripts/verify_certificates.py`).

## 2. Joint polish of all 555 beaten rows

120 s cap per row; 36 rows hit the cap, so they may hold a little more.

**15 rows improved by more than 1e-7; total score gain 1.806e-05** (22.208484395 -> about 22.208466339, before any render padding).

| n | table side | certified side | gain |
|---:|---:|---:|---:|
| 631 | 25.612884694306 | 25.612884389765 | 3.05e-07 |
| 655 | 25.999711088243 | 25.999710789256 | 2.99e-07 |
| 682 | 26.612884694358 | 26.612884383868 | 3.10e-07 |
| 695 | 26.845498370305 | 26.845493885512 | 4.48e-06 |
| 696 | 26.856289410151 | 26.856204547919 | 8.49e-05 |
| 735 | 27.612884694412 | 27.612884384239 | 3.10e-07 |
| 742 | 27.741951400167 | 27.741949910818 | 1.49e-06 |
| 875 | 29.988927001586 | 29.988926643958 | 3.58e-07 |
| 918 | 30.786744709070 | 30.786741550112 | 3.16e-06 |
| 933 | 30.953073868025 | 30.953072347459 | 1.52e-06 |
| 936 | 30.997707704106 | 30.997705818799 | 1.89e-06 |
| 968 | 31.612884694820 | 31.612884462969 | 2.32e-07 |
| 970 | 31.639058840167 | 31.639001573020 | 5.73e-05 |
| 989 | 31.889013674750 | 31.888991030370 | 2.26e-05 |
| 998 | 31.986238620412 | 31.985866680153 | 3.72e-04 |

All 15 pass both `packbody.certify` and the repository's `scripts/verify_certificates.py` (`polish_final/improvements_galois.json`).
These are improvements on **your table**. They have not been shown to beat the public literature. `submission.csv` and `table.json` were not modified.

## 3. The loose_polish_candidates list

* All 20 rows are already jammed: the joint polish recovers at most 9.0e-9 on any of them (`csv_candidates_polished.csv`). None hit the time cap.
* The `dip` column compares each row with a neighbour that has **fewer** squares in the same K. Deleting squares from a packing never needs a bigger box, so best-known margins cannot decrease as n falls: a non-negative dip is expected and is not by itself evidence of looseness.
* Warm-started search on n = 53, 54, 55, 69, 70, 71 (9 min, 2 workers, 1380 episodes) found nothing better. The other 14 rows were polished but not searched.
