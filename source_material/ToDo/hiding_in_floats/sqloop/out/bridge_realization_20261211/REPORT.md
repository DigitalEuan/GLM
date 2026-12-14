# Bridge realization pilot

A 30-second real geometry realization search tested `(11,19,+7)` and `(9,18,+6)` against the P7-augmented library. The `(9,18,+6)` family produced a new realization that crossed its live usefulness threshold. `(11,19,+7)` did not tighten during this run.

| Family | Old `f` | Realized `f` | Live threshold | Gap | Alternative objective | Decision |
|---|---:|---:|---:|---:|---:|---|
| `(9,18,+6)` | `0.725725122017899` | `0.7168974811842261` | `0.725725102020769` | `-0.008827620836542871` | `0.7169263516906935` | threshold crossing |

The alternative objective is threshold-first. The candidate receives no threshold penalty because its gap is negative. Its objective is therefore close to its realized `f`, with a small measured-topology tie-break.

This is a preliminary realization result. It has not yet passed exact donor-library/re-chain analysis, exact composition, certificate export, or full replay. The canonical pool and gadget store remain untouched.

The reproducible runner is `src/realize_bridge.py`. It delegates the real geometry search to `src/evolve.py` and then evaluates the raw states with `src/alternative_topology_objective.py`.
