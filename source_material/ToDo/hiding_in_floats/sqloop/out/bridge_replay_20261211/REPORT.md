# Verified bridge replay

The threshold-crossing `(9,18,+6)` realization was added to a temporary donor store derived from the P7 candidate store. Exact keystone preparation accepted it into the library, where it created three improved target chains. The isolated replay was then run from the verified P7 pool with canonical donor ordering.

## Threshold and objective

The realization had `f=0.7168974811842261` against a live usefulness threshold of `0.725725102020769`. Its threshold gap was `-0.008827620836542871`. The threshold-first alternative objective was `0.7169263516906935`.

The negative gap means the candidate was eligible for exact donor analysis. The objective's small difference from `f` is the measured-topology tie-break; it did not override the threshold decision.

## Temporary library

The temporary store contained the complete P7 candidate store plus the single bridge realization. Exact preparation produced 1,006 donors, 103,091 library entries, and 514 re-chain records. The target-family library entries were:

- `(9,18,+6)`, `f=0.716897481`, weight `0.06853922986649155`, rows `2`.
- `(11,19,+7)`, `f=0.721540003`, weight `0.06624492630247517`, rows `2`.

## Replay result

The replay started at P7 score `22.205572145065386`. Round 1 built three exact improving rows. The resulting score was `22.20511073830447`, a gain of `0.00046140676091610544`.

| Row | P7 side | Bridge side | Reduction | Chain interpretation |
|---:|---:|---:|---:|---|
| 796 | `28.721540004190054` | `28.716897481186997` | `0.004642523003057` | two `(9,18,+6)` gadgets; both recorded at `0.716897` |
| 854 | `29.72572512202077` | `29.72154000344292` | `0.004185118577850` | `(19,11,+7)+(9,18,+6)`; bridge realization replaces the limiting P6/P7 bloat |
| 913 | `30.721540004195102` | `30.716897481187193` | `0.004642522...` | two `(9,18,+6)` gadgets plus `(2,2,+1)` |

The exact replay exported and verified 37 certificate rows. P7 had 35, so the bridge replay added two certificates. Closure changes were zero, maximum state/side error was `3.552713678800501e-15`, and row 692 remained `26.799583446309523`.

## Status

This is an isolated temporary result. The canonical pool and canonical gadget store remain unchanged. The full replay and certificate verifier passed, but promotion still requires explicit authorization.

## Canonical promotion

After explicit authorization, bridge-only promotion was performed. Exactly one record was appended to `data/gadgets.jsonl`: `(9,18,+6)` with `f=0.7168974811842261`. The five historical P7 temporary candidate records were not merged. The verified bridge replay pool replaced `data/best_pool.pkl`.

The post-promotion canonical regression used the promoted pool and 90-gadget canonical store. It found zero further improvements, zero closure changes, and reproduced the score `22.20511073830447` exactly. Exact export again verified 37 certificates.

Backups are in `canonical_backup_20261211T163200NZ/`. No Git commit or push was made.
