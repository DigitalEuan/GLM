#!/usr/bin/env node
/*
 * cycles_multi.js — limitation sweep: the float64 logistic cycle was measured
 * for n = 1 IC. This runs Brent cycle detection for 5 ICs independently.
 *
 * Output: results/controls/js_cycles_multi.json
 */

const fs = require("fs");
const path = require("path");

function brent(x0, CAP) {
  const f = (x) => 4 * x * (1 - x);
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
    if (steps > CAP) return { steps_run: steps, cycle: null, collapse, windowHits };
  }
  // find mu
  let mu = 0;
  tortoise = hare = x0;
  for (let i = 0; i < lam; i++) hare = f(hare);
  while (tortoise !== hare) {
    tortoise = f(tortoise);
    hare = f(hare);
    mu++;
  }
  return { steps_run: steps, cycle: { mu, period: lam }, collapse, windowHits };
}

const CAP = 5e8;
const ics = [0.1, 0.2, 0.3, 0.37, 0.61];
const out = { cap: CAP, runs: {} };
for (const x0 of ics) {
  const t0 = Date.now();
  const r = brent(x0, CAP);
  out.runs["x0_" + x0] = { ...r, wall_ms: Date.now() - t0 };
  console.log(x0, JSON.stringify(out.runs["x0_" + x0]));
}
const periods = Object.values(out.runs)
  .map((r) => r.cycle && r.cycle.period)
  .filter(Boolean);
out.summary = {
  periods: periods,
  entries: Object.values(out.runs).map((r) => r.cycle && r.cycle.mu),
  predicted_2pow_p_over_2: 9.5e7, // 2^(53/2)
};

const outPath = path.join(__dirname, "results", "controls", "js_cycles_multi.json");
fs.mkdirSync(path.dirname(outPath), { recursive: true });
fs.writeFileSync(outPath, JSON.stringify(out, null, 1));
console.log("wrote " + outPath);
