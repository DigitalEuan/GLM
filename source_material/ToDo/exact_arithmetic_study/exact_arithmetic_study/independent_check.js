#!/usr/bin/env node
/*
 * independent_check.js — independent implementation (second language + separate
 * exact-rational library) for the exact-arithmetic visibility study.
 *
 * Everything here is implemented from the model definitions only:
 *   - BigInt rational arithmetic (own Fraction class, gcd-normalised)
 *   - JavaScript Number  = IEEE binary64
 *   - Math.fround        = IEEE binary32 (true single rounding)
 *
 * Checks:
 *   A  GD threshold regime classification (Number vs BigInt-rational)
 *   B  GD stagnation floors (f64 / f32)
 *   C  replicator absorption (f64)
 *   D  replicator odds law (exact, BigInt rational)
 *   E  logistic exact denominators (exact window, cross-check with Python)
 *   F  logistic float32 collapse/cycle agreement (Math.fround vs Python emulation)
 *   G  diffusion exact mass conservation (BigInt rational) + f64 drift
 *   H  Henon flip case (f64 trajectory, escape at step 180)
 *   I  long-run float64 logistic: Brent cycle detection + collapse-window hazard
 *
 * Usage: node independent_check.js          (runs A-H fast)
 *        node independent_check.js --long   (adds I, ~1-2 min)
 */

const fs = require("fs");
const path = require("path");

// ---------------------------------------------------------------- Fraction
function bitLen(a) {
  // O(n) via hex digits; the naive shift loop is O(n^2) on huge BigInts
  if (a === 0n) return 0;
  if (a < 0n) a = -a;
  const hex = a.toString(16);
  return (hex.length - 1) * 4 + (32 - Math.clz32(parseInt(hex[0], 16)));
}

function gcd(a, b) {
  a = a < 0n ? -a : a;
  b = b < 0n ? -b : b;
  while (b) {
    const t = a % b;
    a = b;
    b = t;
  }
  return a;
}

class Fr {
  constructor(n, d = 1n) {
    if (d === 0n) throw new Error("division by zero");
    if (d < 0n) {
      n = -n;
      d = -d;
    }
    // always normalise: unnormalised intermediates make denominators grow
    // doubly-exponentially even when the true value has small denominator
    if (n === 0n) {
      this.n = 0n;
      this.d = 1n;
      return;
    }
    const g = gcd(n, d);
    this.n = n / g;
    this.d = d / g;
  }
  static fromStr(s) {
    // exact parse of decimal strings like "2.00000000000000000001"
    const m = /^(-?)(\d+)(?:\.(\d+))?$/.exec(s);
    if (!m) throw new Error("bad decimal " + s);
    const sign = m[1] === "-" ? -1n : 1n;
    const ip = m[2];
    const fp = m[3] || "";
    const n = sign * BigInt(ip + fp);
    const d = 10n ** BigInt(fp.length);
    return new Fr(n, d);
  }
  add(o) {
    return new Fr(this.n * o.d + o.n * this.d, this.d * o.d);
  }
  sub(o) {
    return new Fr(this.n * o.d - o.n * this.d, this.d * o.d);
  }
  mul(o) {
    return new Fr(this.n * o.n, this.d * o.d);
  }
  div(o) {
    return new Fr(this.n * o.d, this.d * o.n);
  }
  neg() {
    return new Fr(-this.n, this.d);
  }
  abs() {
    return this.n < 0n ? this.neg() : this;
  }
  cmp(o) {
    const l = this.n * o.d;
    const r = o.n * this.d;
    return l < r ? -1 : l > r ? 1 : 0;
  }
  isZero() {
    return this.n === 0n;
  }
  toNumber() {
    // scale-safe conversion for huge numerators/denominators
    if (this.n === 0n) return 0;
    const sign = this.n < 0n ? -1 : 1;
    let n = this.n < 0n ? -this.n : this.n;
    let d = this.d;
    const nb = bitLen(n);
    const db = bitLen(d);
    const sn = Math.max(0, nb - 53);
    const sd = Math.max(0, db - 53);
    const nn = Number(n >> BigInt(sn));
    const dd = Number(d >> BigInt(sd));
    return sign * (nn / dd) * Math.pow(2, sn - sd);
  }
  head() {
    return this.toNumber().toExponential(12);
  }
  denBits() {
    return bitLen(this.d);
  }
}

const F1 = new Fr(1n);
const F0 = new Fr(0n);

const results = {};
function check(name, obj) {
  results[name] = obj;
  console.log("== " + name);
  console.log(JSON.stringify(obj, (k, v) => (typeof v === "bigint" ? v.toString() : v)));
}

// ------------------------------------------------- A: GD threshold regimes
{
  const cases = {
    "G-thresh-plus": ["1", "2.00000000000000000001"],
    "G-thresh-minus": ["1", "1.99999999999999999999"],
    "G-thresh-a3": ["3", "0.666666666666666666666666666667"],
    "G-thresh-1e40": ["1", "2.00000000000000000000000000000000000000001"],
  };
  const out = {};
  for (const [name, [aS, etaS]] of Object.entries(cases)) {
    const a = Fr.fromStr(aS);
    const eta = Fr.fromStr(etaS);
    const m = F1.sub(eta.mul(a));
    const clsEx = m.abs().cmp(F1) > 0 ? "divergent" : "convergent";
    const af = Number(aS);
    const etaf = Number(etaS);
    const mf = 1 - etaf * af;
    const clsF = mf === -1 ? "marginal" : Math.abs(mf) > 1 ? "divergent" : "convergent";
    out[name] = { exact_class: clsEx, f64_class: clsF, m_exact: m.head(), m_f64: mf };
  }
  check("A_gd_threshold_regimes", out);
}

// ------------------------------------------------------ B: GD stagnation
{
  const out = {};
  {
    const c = 1 / 3;
    let x = 1.0;
    let step = null;
    for (let t = 1; t <= 300; t++) {
      const xn = x - 0.5 * (x - c);
      if (xn === x) {
        step = t;
        break;
      }
      x = xn;
    }
    out.f64 = { step, floor: Math.abs(x - c) };
  }
  {
    const fr = Math.fround;
    const c = fr(1 / 3);
    let x = 1.0;
    let step = null;
    for (let t = 1; t <= 300; t++) {
      const xn = fr(x - fr(0.5 * fr(x - c)));
      if (xn === x) {
        step = t;
        break;
      }
      x = xn;
    }
    out.f32 = { step, floor: Math.abs(x - c) };
  }
  out.exact = "residual (1-eta)^t (x0-c) never zero";
  check("B_gd_stagnation", out);
}

// ----------------------------------------------- C: replicator absorption
{
  const out = {};
  for (const x0 of [1e-5, 1e-3, 0.999]) {
    let x = x0;
    let absorbed = null;
    for (let t = 1; t <= 100000; t++) {
      const f1 = 2 * x + 1 * (1 - x);
      const f2 = 1 * x + 2 * (1 - x);
      const xb = x * f1 + (1 - x) * f2;
      x = (x * f1) / xb;
      if (x === 0 || x === 1) {
        absorbed = t;
        break;
      }
    }
    out["x0_" + x0] = { absorbed_step: absorbed, final: x };
  }
  check("C_replicator_absorption_f64", out);
}

// --------------------------------------------------- D: replicator odds law
{
  const x = new Fr(1n, 10n);
  const f1 = new Fr(3n, 2n);
  const f2 = F1;
  let xt = x;
  const odds0 = x.div(F1.sub(x));
  const ratio = f1.div(f2);
  let allHold = true;
  let firstBad = null;
  let pow = F1;
  for (let t = 1; t <= 40; t++) {
    xt = xt.mul(f1).div(xt.mul(f1).add(F1.sub(xt).mul(f2)));
    pow = pow.mul(ratio);
    const pred = odds0.mul(pow);
    const actual = xt.div(F1.sub(xt));
    if (actual.cmp(pred) !== 0) {
      allHold = false;
      firstBad = t;
      break;
    }
  }
  check("D_replicator_odds_law_exact", {
    holds_40_steps: allHold,
    first_bad_step: firstBad,
    statement: "odds_t = odds_0 * (f1/f2)^t exactly in Q",
  });
}

// --------------------------------------- E: logistic exact denominator growth
{
  const r = new Fr(4n);
  let x = new Fr(1n, 10n);
  const dens = [x.denBits()];
  for (let t = 1; t <= 12; t++) {
    x = r.mul(x).mul(F1.sub(x));
    dens.push(x.denBits());
  }
  check("E_logistic_exact_denominator_bits", {
    x0: "1/10, r=4",
    denom_bits_steps_0_to_12: dens,
    strictly_increasing: dens.every((v, i) => i === 0 || v >= dens[i - 1]),
  });
}

// --------------------------------- F: f32 logistic agreement (Math.fround)
{
  const fr = Math.fround;
  const out = {};
  for (const x0 of [0.1, 0.43028189205141043, 0.13997770185610536, 0.40243036295550227]) {
    let x = fr(x0);
    const seen = new Map();
    let collapse = null;
    let period = null;
    for (let t = 1; t <= 20000; t++) {
      if (seen.has(x)) {
        period = t - seen.get(x);
        break;
      }
      seen.set(x, t);
      x = fr(fr(4 * x) * fr(1 - x));
      if (x === 0 || x === 1) {
        collapse = t;
        break;
      }
    }
    out["x0_" + x0] = { collapse_step: collapse, cycle_period: period };
  }
  check("F_logistic_f32_mathfround", out);
}

// ------------------------------- G: diffusion exact mass conservation (Fr)
{
  const N = 8;
  const kappa = new Fr(1n, 5n);
  const corr = new Fr(1n, 20n);
  const theta = new Fr(3n, 10n);
  let u = [];
  for (let i = 0; i < N; i++) u.push(new Fr(1n, BigInt(i + 2)));
  const mass0 = u.reduce((a, b) => a.add(b));
  let exactOk = true;
  for (let t = 1; t <= 12; t++) {
    const h = u.map((v) => (v.sub(theta).cmp(F0) > 0 ? v.sub(theta) : F0));
    const un = [];
    for (let i = 0; i < N; i++) {
      const left = i > 0 ? u[i - 1] : u[0];
      const right = i < N - 1 ? u[i + 1] : u[N - 1];
      const lap = left.sub(u[i].add(u[i])).add(right);
      const gi = corr.mul(h[i].sub(h[(i + 1) % N]));
      un.push(u[i].add(kappa.mul(lap)).add(gi));
    }
    u = un;
    const m = u.reduce((a, b) => a.add(b));
    if (m.cmp(mass0) !== 0) exactOk = false;
  }
  // f64 drift
  let uf = [0.5, 1 / 3, 0.25, 0.2, 1 / 6, 1 / 7, 0.125, 1 / 9];
  const m0 = uf.reduce((a, b) => a + b, 0);
  let maxDrift = 0;
  for (let t = 1; t <= 250; t++) {
    const h = uf.map((v) => Math.max(0, v - 0.3));
    const un = [];
    for (let i = 0; i < N; i++) {
      const left = i > 0 ? uf[i - 1] : uf[0];
      const right = i < N - 1 ? uf[i + 1] : uf[N - 1];
      const lap = left - 2 * uf[i] + right;
      const gi = 0.05 * (h[i] - h[(i + 1) % N]);
      un.push(uf[i] + 0.2 * lap + gi);
    }
    uf = un;
    maxDrift = Math.max(maxDrift, Math.abs(uf.reduce((a, b) => a + b, 0) - m0));
  }
  check("G_diffusion_mass", {
    exact_mass_identity_holds_12_steps: exactOk,
    f64_max_mass_drift_250_steps: maxDrift,
  });
}

// ------------------------------------------------- H: Henon flip case (f64)
{
  const out = {};
  const runs = [
    ["0.26", "-0.3"],
    ["0.26", "-0.26"],
    ["-0.46", "-0.29"],
  ];
  for (const [x0s, y0s] of runs) {
    let x = Number(x0s);
    let y = Number(y0s);
    const a = 1.427;
    const b = 0.3;
    let esc = null;
    for (let t = 1; t <= 6000; t++) {
      const nx = 1 - a * x * x + y;
      y = b * x;
      x = nx;
      if (Math.abs(x) > 100) {
        esc = t;
        break;
      }
    }
    out["x0_" + x0s + "_y0_" + y0s] = { f64_escape_step: esc };
  }
  // exact-rational agreement in the feasible window (16 steps; quadratic
  // maps double the denominator bit-size each step, so the exact window is
  // short by construction -- same reason the Python exact branch dies)
  {
    let x = new Fr(26n, 100n);
    let y = new Fr(-30n, 100n);
    const a = new Fr(1427n, 1000n);
    const b = new Fr(3n, 10n);
    let xf = 0.26,
      yf = -0.3,
      af = 1.427,
      bf = 0.3;
    let firstDiff = null;
    for (let t = 1; t <= 12; t++) {
      const nx = F1.sub(a.mul(x).mul(x)).add(y);
      const ny = b.mul(x);
      x = nx;
      y = ny;
      const nxf = 1 - af * xf * xf + yf;
      yf = bf * xf;
      xf = nxf;
      if (firstDiff === null && Math.abs(x.toNumber() - xf) > 1e-10) firstDiff = t;
    }
    out.exact_window_12 = {
      "first_f64_vs_exact_divergence_step_at_1e-10": firstDiff,
      exact_x_12_head: x.head(),
    };
  }
  check("H_henon_flip_case", out);
}

// --------------------------- I: long-run float64 logistic (Brent + hazard)
function longRun() {
  const x0 = 0.1;
  const f = (x) => 4 * x * (1 - x);
  // Brent cycle detection with a step cap
  const CAP = 5e8;
  let power = 1,
    lam = 1;
  let tortoise = x0,
    hare = f(x0);
  let steps = 1;
  let windowHits = 0;
  let collapse = null;
  while (tortoise !== hare) {
    if (Math.abs(hare - 0.5) < 1.67e-8) windowHits++;
    if (hare === 0 || hare === 1) {
      collapse = steps;
      break;
    }
    if (power === lam) {
      tortoise = hare;
      power *= 2;
      lam = 0;
    }
    hare = f(hare);
    lam++;
    steps++;
    if (steps > CAP) break;
  }
  let mu = null,
    period = null;
  if (tortoise === hare && collapse === null) {
    period = lam;
    tortoise = hare = x0;
    for (let i = 0; i < lam; i++) hare = f(hare);
    mu = 0;
    while (tortoise !== hare) {
      tortoise = f(tortoise);
      hare = f(hare);
      mu++;
    }
  }
  return {
    steps_run: steps,
    cycle_entry_prefix_mu: mu,
    cycle_period: period,
    collapse_step: collapse,
    window_hits: windowHits,
    hazard_per_step: windowHits / steps,
  };
}

const out = {};
check("A-H_done", { note: "fast checks complete" });
if (process.argv.includes("--long")) {
  console.log("running long-run f64 logistic probe (Brent) ...");
  check("I_logistic_f64_longrun", longRun());
} else {
  out.skipped = "run with --long for the f64 cycle probe";
  results["I_logistic_f64_longrun"] = out;
}

const outPath = path.join(__dirname, "results", "controls", "js_check.json");
fs.mkdirSync(path.dirname(outPath), { recursive: true });
fs.writeFileSync(outPath, JSON.stringify(results, null, 1));
console.log("wrote " + outPath);
