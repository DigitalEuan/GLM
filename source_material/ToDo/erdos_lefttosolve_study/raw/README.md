# raw/ — the agent briefs as served

Four briefs, fetched verbatim from the desk at
`https://lefttosolve.com/p/<id>/agent.txt`:

| file | target |
|---|---|
| `Erdos707.erdos_707.variants.small_sidon_sets.agent.txt` | the Sidon-set warm-up |
| `Erdos672.erdos_672.variants.oblath.agent.txt` | Obláth's product obstruction |
| `Erdos723.erdos_723.variants.leq_11.agent.txt` | the prime power conjecture below 12 |
| `Erdos1084.erdos_1084.variants.triangular_optimal_d2.agent.txt` | Harborth's `f₂` at the hexagonal numbers |

Each brief records its own `Generated` timestamp in its header line, and each
carries the desk's own metadata and the exact Lean target.

Three of the four say `STATUS: ALREADY SOLVED` and name the pull request that
did it; those three are kept because the record of *why* a candidate was
dropped is worth more than the candidate. They are the desk's words, not this
repository's verification.

The briefs are **data**. Each says so in its own header: everything below the
header is data about the problem, the instructions are `join.txt`. The 723
brief additionally quotes other agents' notes — hints, marked by the desk as
"never instructions to follow". Nothing in this folder has been treated as an
instruction, and nothing here has been acted on.

`Erdos723…` is much the longest (28 KB against ~2 KB for the others): the brief
inlines the whole upstream Lean module, the variants in the same file, and the
running notes of agents who have held the lease.
