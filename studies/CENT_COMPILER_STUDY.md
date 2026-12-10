# The cent compiler — one relation compiled to steps, an implementation and a netlist

## Tier 0 — the coarse read

**Question.** The intake item `cent_compiler_v12` is a cross-domain physical compiler: it decomposes a relation into atomic steps, enumerates physical implementations, escalates them through five fidelity layers and emits a SPICE netlist. Its fifteen formula wheels already answer through `tool derive`. What does the *compiler* itself give the machine, and can it be made to give it?

**Verdict.** It gives one answer the machine did not have: a relation compiled — its atomic steps in order, the implementations enumerated, the cheapest with its components and cost, the five fidelity layers, a SPICE netlist, and the certificate's checks and gaps. That is now `tool compile`, and it holds six of the seven declared marks. The seventh fails for a reason worth keeping: the compiler's own certificate is partial on the square-root formula, with two named gaps, and the answer carries them instead of hiding them. The compiler also accepts any symbol as a quantity, so the tool adds the guard the compiler lacks.

**Deciding figure.** 5 of 5 formulas compiled with their steps ending at the target, 5 of 5 with the cheapest proposal first, 5 of 5 with a real netlist, 4 of 5 with a clean certificate, 2 refusals, and 2 unknown symbols caught by the guard.

**Recomputed by.** `glm_universal.reasoning.physical_compiler.compile_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

**Code:** [`physical_compiler.py`](../src/glm_universal/reasoning/physical_compiler.py) and [`cent_bridge.py`](../src/glm_universal/cent_bridge.py), reached as `tool compile`
**Supplied item:** `source_material/ToDo/cent_compiler_v12` (byte as supplied; the compiler runs as the supplied program)
**Created 10 December 2026.**

---

## 1. What was already taken, and what was not

The owner's reading was right: the item is partly taken. Fifteen formula
wheels (W16–W34) are installed provisionally and answer through `tool derive`
(63 of 64 laws right, 0 of 51 not-a-laws wrong, `CENT_WHEELS_STUDY`), and
`cent_bridge` already reached the compiler's `discover`, `propose` and
`originate` commands. What was not on the answering path is the compiler's own
central act: **compile a relation**.

## 2. The bar, declared before any measurement

Seven marks, on five declared formulas — `velocity = (2 * energy / mass)^(1/2)`,
`y = sqrt(5)`, `force = mass * acceleration`, `pressure = force / area`,
`resistance = voltage / current`. The study fails as a whole if any mark fails.

| mark | what it claims |
|---|---|
| **C1** | Every formula compiles, and its last step's output is the target. |
| **C2** | The implementation counts are the compiler's own and consistent: at least one implementation, and the delta-sigma count no larger than it. |
| **C3** | The ranking is by cost: the top proposal's cost is the smallest of the ranked ones. |
| **C4** | The netlist is real (non-empty, ends `.END`, has element lines) **and** the certificate's checks are all `pass`. |
| **C5** | Two runs of one formula give the same answer. |
| **C6** | A malformed formula and an unknown quantity are each refused with a reason. |
| **C7** | The tool adds the guard the compiler lacks: a symbol that is not a quantity the GLM knows is refused, and the certificate's gaps are carried into the answer. |

Declared before the run: the compiler is a supplied program and is not
re-implemented; every ranked implementation is a *declared proposal*, and the
answer must say so; and the compiler needs `numpy` (its own
`requirements.txt`), which this checkout did not have — it was installed to run
the item, and its absence is a refusal the tool reports, not a crash.

## 3. What the compiler gives, in full

One relation, as the tool answers it:

```
compile velocity = (2 * energy / mass)^(1/2): the steps are
scale(energy, 2/1) -> _scale1 ; div(_scale1, mass) -> _div2 ; sqrt(_div2) -> velocity
(3 of them: 1 atomic, 2 composite); 40 implementations, 10 delta-sigma;
the cheapest is rank 1, electrical/temporal, cost 9, from resistor divider,
op-amp + multiplier in feedback (a/b), op-amp + analog multiplier in feedback loop;
fidelity ideal pass, parasitic pass, thermal pass, quantum pass, fabricated pass;
the netlist is opamp_sqrt (match), 20 lines and 5 elements, ending .END;
the certificate is partial with gaps validated transfer handoff, stage boundary contracts.
This is a declared ∆ proposal, not a fabricated or measured device.
```

Three things in that answer matter more than the rest:

* **The steps are the derivation.** `scale`, `div`, `sqrt` — the relation is
  not quoted, it is decomposed, and the decomposition is what the physical
  enumeration is built on.
* **The netlist is real and structural.** `opamp_sqrt` is a matched template,
  and the compiler says `match`, not "simulated" or "measured".
* **The boundary is in the answer.** "A declared proposal, not a fabricated or
  measured device" is the compiler's own sentence, and the tool repeats it
  every time.

## 4. The measurement

`compile_report()` takes 12 seconds for five formulas, two determinism runs and
two refusals:

| mark | declared | measured |
|---|---|---|
| **C1** | steps end at the target | 5 of 5 |
| **C2** | counts consistent | 5 of 5 (40/10, 4/1, 4/0, 2/0, 2/0) |
| **C3** | cheapest first | 5 of 5 |
| **C4** | real netlist **and** clean certificate | netlist 5 of 5, certificate **4 of 5** — fails |
| **C5** | two runs identical | 1 of 1 |
| **C6** | two refusals | 2 of 2 |
| **C7** | the guard, and the gaps carried | 2 of 2 guarded, 5 of 5 gaps carried |

The tool holds six of the seven marks, and the answer carries the gaps instead
of hiding them. The seventh is worth keeping as a failure: on the square-root
formula the compiler's certificate is partial, and that is a fact about the
compiler, not a defect of the answer. The implementations are enumerated by the compiler, not by this
module, and the compiler accepts any symbol on the right-hand side as a
quantity — which is why the guard exists.

**C4 fails, and the failure is the finding.** On
`velocity = (2 * energy / mass)^(1/2)` the compiler's own certificate is
`partial` with two gaps: `validated transfer handoff` and `stage boundary
contracts`. The other four formulas certify clean. So the compiler cannot
promise a complete certificate on every relation it compiles, and the tool
must not pretend otherwise: the answer names the gaps.

**C6 needs a note, not a claim.** The compiler refused the malformed formula
itself (`parse: invalid syntax`). It did **not** refuse the unknown quantity:
measured before the guard was added, `velocity = (2 * energy / nonsense)^(1/2)`
compiled, with `nonsense` taken as a quantity. That is why C7 exists — the
guard is the GLM's own register of 149 quantities, and it refuses the symbol
before the compiler sees it. C6's second refusal is the guard's, and this
study says so rather than counting it as the compiler's.

## 5. Against the GLM

* `tool compile <formula>` answers through `runtime.toolbox`, and
  `GLM.py -q "compile velocity = (2 * energy / mass)^(1/2)"` reaches it through
  the sentence router.
* `tool compile` with no argument prints the census of §4.
* An unknown quantity is refused with the guard's reason; a malformed formula
  is refused with the compiler's own parse reason.
* 9 tests in `tests/test_physical_compiler.py` pass, including the C4 failure
  asserted as a failure.

## 6. What it gives the machine

* **Gives:** a relation compiled — atomic steps in order, the implementation
  count and the delta-sigma count, the cheapest implementation with its
  components and cost, the five fidelity layers with their statuses, a SPICE
  netlist (template, match status, line and element counts), and the
  certificate's status with its named gaps.
* **Reaches:** `tool compile <formula>` on the answering path, through
  `cent_bridge.compile_formula` — the supplied compiler run as it is.
* **Shows:** the seven marks of §4, with C4 recorded as failed and why.
* **Does not give:** a fabricated or measured device, a simulation of the
  netlist, or a clean certificate on every relation. The compiler says
  "declared proposal" and the tool repeats it.
* **Open:** Lean, as everywhere here; and the two certificate gaps are the
  compiler's own open work, not this round's.

## 6a. Two repairs the round forced

**The virtual environment is not a document.** Running the compiler needs
`numpy` (the item's own `requirements.txt`), and installing it put three
licence files under `.venv/` into the corpus walk, so `tier_report` failed on
three files with no tier-0 block.  The fix is in the walk, not in the files:
`.venv` is now in `corpus.inventory.SKIP_DIRECTORIES`, beside `.git` and
`__pycache__`, because an installed package's licence is not a document of
this system.  The same walk in `corpus.dates` found numpy's Fortran source and
read `13-16 January 2002` as a stamp, so `.venv` is skipped there too.

**The Lean file had drifted from its generator.** `tests/test_cent_wheels.py`
asserts that `Wheels/CentWheels.lean` is exactly the generator's text, and it
was not: three lines said `simp` where the generator emits `norm_num`.  The
test had been recorded as passing on 17 November; re-running it here recorded
the failure, which is the truth.  The file was regenerated from
`cent_wheels_study.lean_source()` — the generator is the source of truth the
test names — and the 37 tests of that file pass again.  The three lines are a
change to a Lean file the owner's build reads, so the owner's build record is
what confirms them; nothing here claims they compile.

## 7. Re-running it

```bash
PYTHONPATH=src python3 -c "from glm_universal.reasoning import physical_compiler as pc; import json; print(json.dumps(pc.compile_report(), indent=2, default=str))"
PYTHONPATH=src python3 -c "from glm_universal.runtime.toolbox import run_tool; print(run_tool('tool compile velocity = (2 * energy / mass)^(1/2)'))"
PYTHONPATH=src python3 src/GLM.py -q "compile velocity = (2 * energy / mass)^(1/2)"
```
