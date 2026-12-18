/* Numeric unit checks for sim-core.js. Run with: node sim-core.test.js
 * These checks pin the exact values the pages display and double as the
 * test vectors for the Android port (see README.md). They check the
 * arithmetic of the simulations; they are not proofs of the mathematics
 * the simulations illustrate. */
"use strict";
const assert = require("node:assert/strict");
const sim = require("./sim-core.js");

let checks = 0;
function near(actual, expected, label, tol = 1e-12) {
  checks += 1;
  assert.ok(
    Math.abs(actual - expected) <= tol,
    `${label}: expected ${expected}, got ${actual}`
  );
}
function equal(actual, expected, label) {
  checks += 1;
  assert.strictEqual(actual, expected, `${label}: expected ${expected}, got ${actual}`);
}

/* --- disk coordinate w = s/(1-s) --- */
let w = sim.diskW(0, 0);
near(w.re, 0, "w(0) re"); near(w.im, 0, "w(0) im"); near(w.abs, 0, "w(0) abs");
w = sim.diskW(0.5, 0);
near(w.re, 1, "w(1/2) re"); near(w.im, 0, "w(1/2) im"); near(w.abs, 1, "w(1/2) abs");
w = sim.diskW(0.5, 1);
near(w.re, -0.6, "w(1/2+i) re"); near(w.im, 0.8, "w(1/2+i) im"); near(w.abs, 1, "w(1/2+i) abs");
w = sim.diskW(0.25, 0);
near(w.re, 1 / 3, "w(1/4)"); near(w.abs, 1 / 3, "|w(1/4)|");
w = sim.diskW(0.75, 0);
near(w.re, 3, "w(3/4)"); near(w.abs, 3, "|w(3/4)|");
w = sim.diskW(-0.5, 0);
near(w.re, -1 / 3, "w(-1/2)");
equal(sim.diskW(1, 0).pole, true, "s=1 is the pole");
equal(sim.diskW(1, 0.5).pole, false, "s=1+0.5i is not the pole");

/* Classification boundaries agree with |w| against 1. */
equal(sim.classifySigma(0.5), "critical", "sigma=1/2 critical");
equal(sim.classifySigma(0.49), "interior", "sigma<1/2 interior");
equal(sim.classifySigma(0.51), "exterior", "sigma>1/2 exterior");
for (const [sigma, t] of [[-0.5, -10], [0.2, 3.7], [0.5, -10], [0.8, 0.1], [1.5, 10], [1, 2]]) {
  const a = sim.diskW(sigma, t).abs;
  const cls = sim.classifySigma(sigma);
  checks += 1;
  assert.ok(
    (cls === "critical" && Math.abs(a - 1) < 1e-12) ||
    (cls === "interior" && a < 1) ||
    (cls === "exterior" && a > 1),
    `classification/|w| agree at sigma=${sigma}, t=${t}: |w|=${a}, ${cls}`
  );
  /* The shadow maps w to 1/w, so the moduli multiply to 1. */
  const shadowAbs = sim.diskW(1 - sigma, -t).abs;
  near(a * shadowAbs, 1, `|w|*|w_shadow|=1 at sigma=${sigma}, t=${t}`, 1e-9);
}

/* Conjugate quartet at a generic point, and its collapse on the line. */
const q = sim.shadowQuartet(0.25, 2);
equal(q.length, 4, "quartet has four members");
near(q[0].sigma, 0.25, "quartet s sigma"); near(q[0].t, 2, "quartet s t");
near(q[1].sigma, 0.75, "quartet 1-s sigma"); near(q[1].t, -2, "quartet 1-s t");
near(q[2].sigma, 0.25, "quartet conj sigma"); near(q[2].t, -2, "quartet conj t");
near(q[3].sigma, 0.75, "quartet 1-conj sigma"); near(q[3].t, 2, "quartet 1-conj t");
near(q[0].w.re * q[1].w.re - q[0].w.im * q[1].w.im, 1, "w(s)*w(1-s) re = 1", 1e-12);
near(q[0].w.re * q[1].w.im + q[0].w.im * q[1].w.re, 0, "w(s)*w(1-s) im = 0", 1e-12);
const qc = sim.shadowQuartet(0.5, 2);
near(qc[0].sigma, qc[3].sigma, "on the line s and 1-conj(s) share sigma");
near(qc[0].t, qc[3].t, "on the line s equals 1-conj(s)");

/* --- prime window: visible exactly when lag v < window length L --- */
near(sim.primeLag(2), 0.6931471805599453, "log 2");
near(sim.primeLag(3), 1.0986122886681098, "log 3");
near(sim.primeLag(5), 1.6094379124341003, "log 5");
equal(sim.annihilatorVisible(Math.log(2), 0.69), false, "log2 hidden at L=0.69");
equal(sim.annihilatorVisible(Math.log(2), Math.log(2)), false, "boundary v=L is not visible");
equal(sim.annihilatorVisible(Math.log(2), 0.7), true, "log2 visible at L=0.70");
equal(sim.annihilatorVisible(Math.log(5), 1.2), false, "log5 hidden at default L=1.2");
equal(sim.annihilatorVisible(Math.log(3), 1.2), true, "log3 visible at default L=1.2");
near(sim.overlapFraction(0, 1.2), 1, "overlap at lag 0");
near(sim.overlapFraction(1.2, 1.2), 0, "overlap at lag L");
near(sim.overlapFraction(2, 1.2), 0, "overlap beyond L");
near(sim.overlapFraction(0.6, 1.2), 0.5, "overlap at lag L/2");
near(sim.A2, Math.SQRT2 * Math.log(2), "A2 = sqrt(2) log 2");
near(sim.A2, 0.9802581434685472, "A2 numeric value");
near(sim.cosTerm(Math.log(2), 0), 1, "cos(v*0)");
near(sim.cosTerm(Math.log(2), Math.PI / Math.log(2)), -1, "cos(v * pi/v)");
const state = sim.primeWindowState(1.2);
equal(state.map((s) => s.visible).join(","), "true,true,false", "default window visibility 2,3,5");

/* --- Virasoro modes --- */
let m = sim.virasoroModes(0);
near(m.c, 1, "c(0)"); near(m.h, 0.25, "h(0)"); near(m.kappaRe, 0.5, "kappa(0) re"); near(m.kappaIm, 0, "kappa(0) im");
m = sim.virasoroModes(1);
near(m.c, 13, "c(1)"); near(m.h, 1.25, "h(1)"); near(m.kappaIm, 1, "kappa(1) im");
m = sim.virasoroModes(5);
near(m.c, 301, "c(5)"); near(m.h, 25.25, "h(5)");
m = sim.virasoroModes(2.5);
near(m.c, 76, "c(2.5)"); near(m.h, 6.5, "h(2.5)");
/* Shadow invariance and h = kappa(1-kappa), checked at several tau. */
for (const tau of [0, 0.3, 1, 2.5, 5]) {
  const a = sim.virasoroModes(tau);
  const b = sim.virasoroModes(-tau);
  near(a.c, b.c, `c shadow-invariant at tau=${tau}`);
  near(a.h, b.h, `h shadow-invariant at tau=${tau}`);
  near(a.kappaRe * (1 - a.kappaRe) + a.kappaIm * a.kappaIm, a.h, `h=kappa(1-kappa) at tau=${tau}`);
  near(a.shadowKappaIm, -tau, `shadow kappa im at tau=${tau}`);
}

/* Ranges are the labelled ranges the pages state. */
equal(sim.DISK_RANGES.sigma.min, -0.5, "sigma min"); equal(sim.DISK_RANGES.sigma.max, 1.5, "sigma max");
equal(sim.DISK_RANGES.t.min, -10, "t min"); equal(sim.DISK_RANGES.t.max, 10, "t max");
equal(sim.VIRASORO_RANGES.tau.min, 0, "tau min"); equal(sim.VIRASORO_RANGES.tau.max, 5, "tau max");
equal(sim.clamp(99, -0.5, 1.5), 1.5, "clamp high"); equal(sim.clamp(-99, -0.5, 1.5), -0.5, "clamp low");

console.log(`sim-core.test.js: all ${checks} numeric checks passed.`);
