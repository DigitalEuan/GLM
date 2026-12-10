# Reachability Boundary Study: Discrete-Tick Processes and the Computable Wall

**Author:** E R A Craig, New Zealand, info@digitaleuan.com
**Date:** 2026-12-08  
**Lean Specification:** `RequestProject/GLM/Boundary.lean` (`GLM.Boundary`)  
**Runtime Module:** `reachability_boundary.py`  
**Faculty Moved:** `refuse` (unifies discrete-tick enclosure certification and uncomputable refusal under one kernel specification)
**Parent Study:** the Geometric Language Machine (GLM) https://github.com/DigitalEuan/GLM

---

## Tier 0 — the coarse read

**Question.** What is the exact reachability boundary of the four rational arithmetic operations when equipped with discrete ticks, and what remains impossible?

**Verdict.** Every computable real number—including higher-degree algebraic roots (\(\sqrt[3]{2}\), \(\cos 20^\circ\)) and computable transcendentals (\(\pi\), \(e\))—is certifiably reachable via shrinking rational enclosures (`GLM.Boundary.CertifiablyReachable`), leaving only uncomputable limits without a modulus of convergence (Chaitin's \(\Omega\)) outside the boundary (`GLM.Boundary.final_refusal_wall`).

**Deciding figure.** 5 of 5 pre-registered checks verified (`cbrt(2)` enclosed to \(2^{-21}\), \(\pi\) enclosed to \(< 10^{-14}\), budget refusal `UNDECIDED_WITHIN_BUDGET`, \(\Omega\) refused `NO_CERTIFICATE`, and 1 of 1 mutated bound rejected) with 0 `sorry` in `GLM.Boundary.lean`.

**Recomputed by.** `python3 -I reachability_boundary.py`

---

## 1. Boundary Statement

Every value (or point, or state) that is certifiably reachable from a unit distinction by a discrete-tick process (`GLM.Boundary.TickProcess`) can be obtained using only computable sequences of the four exact rational arithmetic movements (\(+, -, \times, \div\)) under deterministic, conflict-free parallelism.

Equivalently, in algebraic and computational language:
The **certifiably reachable numbers** (`GLM.Boundary.CertifiablyReachable`) are not static points, but the **computable real numbers**—the exact rational sequences `val(t) : ℚ` and shrinking error bounds `bound(t) : ℚ` generated from \(\mathbb{Q}\) by a computable, live process of rational operations and conditional branching. Each discrete tick \(t \in \mathbb{N}\) corresponds to a concrete, deterministic state transition over versioned rational registers, accompanied by a machine-checkable certificate proving \(|v(t) - x| \le b(t)\) with \(b(t) \to 0\).

It does not say “all mathematics” or “all numbers” or “instantaneous completion.”

### Classical Impossibilities Caught Inside the Boundary
* **Higher-degree algebraic roots** (doubling the cube \(\sqrt[3]{2}\), trisecting an arbitrary angle \(\cos 20^\circ\), and constructing any regular \(n\)-gon) are captured inside `GLM.Boundary.CertifiablyReachable` via computable rational bisection (`GLM.Boundary.BisectionStep`, `GLM.Boundary.bisection_width`), shrinking the enclosure interval as \(2^{-t}\).
* **Computable transcendental numbers** (squaring the circle \(\sqrt{\pi}\), \(\pi\), and \(e\)) are captured inside `GLM.Boundary.CertifiablyReachable` via computable rational series enclosures (`GLM.Boundary.enclosed_series_reachable`), such as Machin’s arctangent loop.

### The Single Remaining Wall (Impossibility & Refusal Boundaries)
* **Static infinite precision in one step** (storing \(\sqrt{2}\), \(\pi\), or \(e\) as a terminal float without a process) is impossible; floating-point approximation is strictly banned (Directive D7).
* **Uncomputable numbers** (such as Chaitin’s halting probability \(\Omega\)) lie beyond the final computable wall (`GLM.Boundary.BeyondComputableWall`): while a monotonic lower-bound stream may run, no computable rational error bound \(b(t)\) can ever both enclose the target and shrink to zero, forcing a hard refusal (`¬ GLM.Boundary.CertifiablyReachable x` via `GLM.Boundary.final_refusal_wall`).
* **Undecidable or unprovable claims past a declared budget** (such as non-halting loops with untracked growth, unsplit prime cofactors, or deep-hole ties) cannot be guessed; the machine enforces a named refusal (`NO_CERTIFICATE`, `UNDECIDED_WITHIN_BUDGET`, or `TIE`).

Any number or state lacking a computable, algorithmic generator with a provable error bound lies outside the reach of pure rational-tick computation—and is met not with an approximation, but with a named, formal refusal.

---

## 2. Pre-Registered Marks & Verification Ledger

| Mark | Check | Expected | Measured | Status |
|---|---|---|---|---|
| **M1** | `GLM.Boundary.lean` builds cleanly with 0 `sorry` and standard axioms only | 0 `sorry` | 0 `sorry` | **PASS** |
| **M2** | \(\sqrt[3]{2}\) bisection at \(t = 20\) certifies \((v - b)^3 < 2 < (v + b)^3\) with \(b = 2^{-21}\) | `CERTIFIED` | `CERTIFIED` (\(b = 1/2097152\)) | **PASS** |
| **M3** | \(\sqrt[3]{2}\) at \(t = 5\) with target \(\varepsilon = 2^{-20}\) refuses by budget | `UNDECIDED_WITHIN_BUDGET` | `UNDECIDED_WITHIN_BUDGET` | **PASS** |
| **M4** | \(\pi\) Machin series at \(t = 10\) achieves certified bound \(b < 10^{-14}\) | `CERTIFIED` | `CERTIFIED` (\(b \approx 5.83 \times 10^{-16}\)) | **PASS** |
| **M5** | Modulus-free \(\Omega\) stream refuses and mutated \(\sqrt[3]{2}\) bound is rejected | `NO_CERTIFICATE` + reject | `NO_CERTIFICATE` + rejected | **PASS** |
