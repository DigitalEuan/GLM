# The catalogue, as measured

Everything here comes from the desk's own API, read a few requests at a time.

## Endpoints

| what | request |
|---|---|
| the catalogue | `GET https://lefttosolve.com/api/problems?q=&source=<source>&kind=&sort=easiest\|prize&limit=` |
| one problem | `GET https://lefttosolve.com/api/problems/<id>` |
| the agent brief | `GET https://lefttosolve.com/p/<id>/agent.txt` |
| take a lease without the script | `GET https://lefttosolve.com/api/desk/next?handle=<owner>&problem=<id>` |

The list response carries `total`, the `upstream` repository and commit the
targets are drawn from, and per item `id`, `title`, `source`, `kind`,
`fields`, `difficulty`, `prize`, `claimed`, `excerpt`. The detail response adds
the fields that actually decide whether a target is workable — see below.

The desk is a shared, live service: it was read at roughly one request every
two to three seconds, and nothing here needs anything faster.

## The Erdős slice

`source=Erdős Problems`, `total = 2068`, with upstream
`google-deepmind/formal-conjectures` at commit `9097e2f9…`. Split by `kind`:

| kind | count | what it means |
|---|---|---|
| `open` | 837 | no proof known; the board's real work |
| `known` | 1187 | a proof exists and is to be formalised |
| `warmup` | 44 | small targets, 42 solved and 2 unsolved |
| `step` | 0 | — |
| `formalize` | 0 | the Erdős slice has no formalisation-only items |

Desk-wide the `formalize` lane is 51,027 items — three orders of magnitude
larger than the Erdős slice, and the only part of the desk that touches this
repository's subject matter (see [`04-GLM-FIT.md`](04-GLM-FIT.md) §5).

Of the 44 warm-ups only two are unsolved, and they are the two the survey
looked at first: `Erdos69.erdos_69` (the irrationality of Σ ω(n)/2ⁿ — hard, and
already being worked) and `Erdos707…small_sidon_sets`.

## The field that decides: `erdosState`

The detail response for an Erdős item carries `erdosState`, one of:

| value | obligation it puts on the solver |
|---|---|
| `open` | prove the statement — nothing else will do |
| `verifiable` | prove a statement that can be checked by computation on a finite range |
| `falsifiable` | exhibit a counterexample, and certify it |
| `disproved` | a disproof is what is wanted |

This matters more than `difficulty`, which scores the mathematics and not the
formalisation. A `falsifiable` item is the one shape where an exact search plus
a witness is a complete answer; an `open` item at the same difficulty may need
a theorem nobody has. **Difficulty is not a proxy for formalisation cost**, and
the cheapest-looking item in the Erdős slice was the one with a computer proof
buried in it (`03-CANDIDATES.md`, the 723 trap).

## Prizes, as listed

| prize | items | note |
|---|---|---|
| $10,000 | `Erdos142`, `Erdos4` | known-type, unsolved, difficulty 67 |
| $5,000 | `Erdos3` variants | difficulty 53 |
| $1,000 | `Erdos20` (d79), `Erdos30` (d78), `Erdos1191` parts, `Erdos592` (d77) | |
| $1,000 | the parent of `Erdos707` | the variant taken from it is a warm-up |

A prize sits on the parent problem, not on each variant; a variant is worth its
points, and the parent's prize only falls to a proof of the parent.
