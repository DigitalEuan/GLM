# Pilot probes (design stage, 2026-12-02)

Run before `PREREGISTRATION.md`; used only to fix event definitions and thresholds.
NOT counted as confirmatory evidence (see PREREGISTRATION for the distinction).

Raw observations (inline shell scripts, seeds as noted):

1. logistic r=4 float64 (seed 0, x0=0.1 and 4 random ICs): no collapse, no cycle
   within 2e6 steps.
2. logistic r=4 float32 struct emulation (seed 7): 42/200 orbits collapsed to
   x=1.0→0.0 within 20 000 steps (collapse steps 8…2099, median ~1209 among
   collapsers); 158/200 entered a cycle of period 4344 (entry 4.4e3–6.6e3).
   Window analysis: collapse occurs when fl(4x(1−x)) rounds to 1.0, i.e.
   |x−0.5| < 8.64e-5; the cycled orbit never enters that window (0 hits in 2e6).
3. logistic invariant density: float64 (1e6 steps) bins
   [204995, 89807, 73980, 66651, 63737, 64210, 66874, 74002, 90505, 204238]
   ≈ arcsine law [0.205, 0.09, 0.074, 0.067, 0.064, ...]; decimal-50 (2e5 steps)
   same shape; means 0.499996 / 0.500182.
4. Hénon b=0.3 (seed 3/5/17): orbit from (0,0) bounded for a ≤ 1.42, escapes for
   a ≥ 1.44. Crisis band a ∈ [1.415, 1.445]: 21/960 ICs showed f64-vs-dec60
   escape-decision flips (all at a = 1.427, i.e. 21/60 within that a); 203/960
   showed escape-time gaps > 50 steps. At a ∈ [1.78, 1.91]: 0/560 flips
   (fast robust escapes).
5. GD threshold (a=1, η='2.00000000000000000001'): exact multiplier
   −1.00000000000000000001 (divergent); float64 parses η=2.0 → m=−1.0 (marginal);
   after 20 float steps x = +1.0 (oscillating) while exact |x| grows.
6. GD stagnation (c=1/3, η=1/2): float64 stuck after 200 steps at |x−c| = 5.55e-17;
   float32 stuck at 2.98e-8 = 2^-25.
7. replicator [[2,1],[1,2]] (seed-independent): x0=1e-5 absorbs to x=0.0 at step
   1058 (f64), x0=1e-3 at 1065; x0=0.5 exactly fixed (all semantics agree);
   x0=0.999 stagnates at 0.9999999999999999. Constant-fitness odds law verified
   exactly 30 steps.
8. diffusion (first probe): a *non-conservative* correction produced mass drift 0.45
   over 200 steps — probe bug (correction not telescoping), which motivated the
   conservative cyclic-telescoping design used in the study.
