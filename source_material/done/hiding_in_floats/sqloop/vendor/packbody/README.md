# PackBody

A self-directing search engine for packing n unit squares into the smallest
square. You give it values of n and time; it chooses what to try, remembers what
worked, and only claims a result after an exact rational certificate passes.

## The body

| part | file | what it does |
|---|---|---|
| muscle and reflexes | `core/packcore.cpp` | overlap energy with an analytic gradient, L-BFGS relaxation, 8 kinds of perturbation (basin hopping at a fixed box) |
| squeeze | `packbody/squeeze.py` | sequential LP on positions, **angles** and side together, down to a jammed local optimum |
| touch | `squeeze.contact_forces` | LP duals give a contact force per square; used to pick which square to drop when borrowing from n+1 |
| births | `packbody/genesis.py` | random fill, lattice with a tilted grain or band, mutation, crossover, borrow from n+1 / n-1, exact L-strip growth |
| brain | `packbody/brain.py` | UCB bandits choose the n, the kind of birth and how hard to compress; perturbation habits are reweighted by what pays |
| memory | `packbody/memory.py` | up to 16 distinct elite packings per n, habit statistics, journal; stop and resume any time |
| conscience | `packbody/certify.py` | standard-library `Fraction` verification; a float never decides a verdict |
| face | `packbody/view.py` | `report.html`, refreshed while it runs |

## Install

Tested on Linux only. Needs Python 3.9+, `numpy`, `scipy` (1.9+), and a C++17 compiler (macOS:
`xcode-select --install`). The C++ core compiles itself on first run.

    pip install numpy scipy
    python3 tests/test_packbody.py

## Use

    # let it search (Ctrl-C to stop; the same command resumes)
    python3 run.py evolve --n 28-30 --memory memory/m28
    open memory/m28/report.html

    # start from your table instead of from nothing
    python3 run.py evolve --n 53-55 --warm PATH/workspace/submission/table.json --memory memory/m53

    # blind benchmark: the table is only used as a stopwatch
    python3 run.py bench --n 11,17,29 --ref PATH/table.json --minutes 6

    # tighten every beaten row of a table, certify, and propagate gains
    python3 run.py polish --table PATH/table.json --out results/polish

    # re-check certificates; export them for squares_in_squares/scripts/verify_certificates.py
    python3 run.py certify results/polish/certificates/*.json
    python3 run.py export results/polish/certificates/*.json --out packbody_galois.json

`--workers` defaults to the number of cores. Each target can also borrow from its
neighbours, so give it a run of consecutive n (and `--warm` imports n-1 and n+1).

## What is exact and what is not

* Search (relaxation, LP) is **floating point**. It only proposes.
* Randomness is **deterministic pseudo-randomness**: a stream keyed by
  (seed, episode). With the same machine, libraries, seed, worker count and
  `--episodes`, a run replays exactly. A `--minutes` run does not stop at the
  same episode each time. If your rules exclude pseudo-random streams anywhere
  in a search, this engine does not satisfy them.
* Certificates are exact: angles become rational `t = tan(theta/2)`, corners are
  rational, separation is decided by the separating-axis theorem in `Fraction`.
  A certificate proves an **upper bound** only. It says nothing about optimality.

## Measured results

See `results/RESULTS.md`.

## Known limits

* Blind search is demonstrated up to n = 41, and not reliably there (see results).
  Nothing here shows it can find structures at n in the hundreds from nothing.
* No new record against the public literature is claimed.
* The LP step is the bottleneck for large n (seconds per iteration set near
  n = 1000). A custom sparse active-set solver would be the next speed gain.
* Highly symmetric constructions (n = 40) can be missed for a long time.
* One run with one seed is one sample; times to a given side vary widely.
