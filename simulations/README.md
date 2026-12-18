# GPPWiki simulations

Three interactive simulations for the encyclopedia. Each simulation computes
the actual mathematics it displays, labels its parameters and their ranges,
and states in complete sentences which claims are exact and which are
illustrative. No simulation is presented as a proof, and every page says so.

The design follows the site rules: timeless professional presentation,
complete sentences, the gold `#D99A16` used for lines and rules only and
never for body text, dark and light themes from the variables in
`../assets/css/main.css`, and accessible controls. Every control is a
slider, a number input, or a button, every panel carries a text label for
anything a gold line means, every number also appears in a readout table,
and nothing animates, so the pages are still under a reduced-motion
setting.

## Files

```
site/simulations/
  disk-shadow.html     the s-plane and w-plane explorer
  disk-shadow.js       its rendering and controls
  prime-window.html    the prime-window and sewing explorer
  prime-window.js      its rendering and controls
  virasoro-modes.html  the Virasoro mode explorer
  virasoro-modes.js    its rendering and controls
  sim-core.js          the shared exact mathematics, with no DOM code
  sim-core.test.js     numeric unit checks and Android test vectors
  sim-ui.js            browser-only canvas and control helpers
  simulations.css      simulation styling from the main.css variables
  README.md            this file
```

The only edit outside this directory is one Simulations link section in
`../index.html`, after the reading paths. The concept pages were not edited,
because another lane may be editing the shared templates in parallel. The
integration points for a later pass are these: link
`concepts/shadow-involution-and-disk.html` to `disk-shadow.html`, link
`concepts/e-corr-and-sewing.html` to `prime-window.html`, and add
`virasoro-modes.html` beside whichever concept article first covers the
Virasoro stack. Each simulation page already links back to its concept
article, so the reverse links are the only missing half.

## Shared logic specification

`sim-core.js` is the single source of truth for every displayed number. It
contains no DOM code, and the Android port is a function-for-function
translation of it into Kotlin. In the browser it exposes `window.GppSim`.
Under Node it is a CommonJS module, which is how the tests load it. All
arithmetic is IEEE-754 double precision on both platforms, and the Kotlin
port uses `Double` throughout so that the test vectors agree.

### The disk and shadow explorer

The parameter is s = σ + it, with σ in [−0.5, 1.5] in steps of 0.01 and t in
[−10, 10] in steps of 0.05. The initial point is σ = 0.5 and t = 2. The
functions are the following.

- `diskW(sigma, t)` returns w = s/(1−s), computed as
  `re = (σ(1−σ) − t²) / ((1−σ)² + t²)` and `im = t / ((1−σ)² + t²)`,
  together with `abs` and `arg`. At s = 1 the function returns `pole: true`
  with null components, and the page reports w as undefined rather than
  drawing a large number.
- `classifySigma(sigma)` returns `critical` when |σ − 1/2| ≤ 1e-12,
  `interior` when σ < 1/2, and `exterior` when σ > 1/2. The classification
  by σ is the classification by |w| against 1, because
  |w|² = (σ² + t²)/((1−σ)² + t²) and the numerator minus the denominator
  is 2σ − 1.
- `shadowQuartet(sigma, t)` returns s, 1−s, conjugate(s), and
  1−conjugate(s), each with its image under w and its classification.

The exact label covers the map, the shadow reading w ↦ 1/w, the
classification, and the quartet. The illustrative label covers the wider
reading in which the discs pulled out by 0 and by −0 give four hemispheres
and two spheres. That reading is exposition in the concept article, and the
simulation neither computes it nor establishes it.

### The prime-window explorer

The parameter is the window length L in [0.25, 3] in steps of 0.01, with
initial value 1.2. The primes shown are 2, 3, and 5. The functions are the
following.

- `primeLag(p)` returns log p, the natural logarithm.
- `overlapFraction(v, L)` returns max(0, 1 − |v|/L), the normalised
  autocorrelation overlap of a rectangular window of length L at lag v.
- `annihilatorVisible(v, L)` returns |v| < L. The boundary v = L is not
  visible, because the overlap there is zero.
- `A2` is the constant 2 log 2/√2, evaluated once.
- `cosTerm(v, r)` returns cos(vr), and the drawn curve is the overlap
  fraction times this cosine over r in [0, 20].
- `primeWindowState(L)` returns the lag, visibility, and overlap for each
  of the primes 2, 3, and 5.

The exact label covers the autocorrelation support rule and its source
scope, which is the finite rectangular window and nothing wider. The
illustrative label covers the application of the rule to the sewing
identity and to e_corr, the overlap scaling of the drawn cosine, and the
displayed coefficient A₂, which the page evaluates exactly and does not
derive.

### The Virasoro mode explorer

The parameter is τ in [0, 5] in steps of 0.01, with initial value 1. The
function `virasoroModes(tau)` returns c = 1 + 12τ², h = 1/4 + τ²,
κ = 1/2 + iτ, the shadow parameter −τ, and the shadow point 1 − κ. Over the
stated range c runs from 1 to 301 and h runs from 0.25 to 25.25. The shadow
τ ↦ −τ leaves c and h unchanged and sends κ to 1 − κ, and h = κ(1−κ) holds
exactly.

The exact label covers the algebra in τ. The status label states that the
Virasoro stack is not on the main branch of GPPVerify at the pinned commit.
That statement was verified against the extraction data pinned at commit
29eb87b7d2e2f1931d46c6b279c9b4328ed4726e: a case-insensitive search of the
1,714 module names (including the root module) and the 18,388 declaration
names in `../../extraction/data/` finds zero names containing Virasoro, zero
containing Witt, and zero containing Feigin. Modules with Fock in the name
do exist at the pin, and none of them is the Virasoro stack. When the stack
merges, the status statement on the page and in this file is to be revised
in the same change that updates the pin.

## Android port

The Android edition reads the same generated JSON as the web encyclopedia
and works fully offline, and the simulations port under the same rules. The
port is specified here and summarised in `../../android/README.md`. No
Android code was changed by the simulations lane.

The port has three parts. The first part is the mathematics: translate
`sim-core.js` into a Kotlin file, for example
`ui/simulations/SimCore.kt`, with the same function names, the same ranges
and steps, and `Double` arithmetic throughout. The pole case returns a
sealed result or a nullable value, never a large finite number. The second
part is the screens: one Compose screen per simulation, with a Material 3
`Slider` and a numeric text field for each parameter, the same labelled
ranges in text, the same preset buttons, the same readout tables as text,
and a `Canvas` for each panel with the gold `#D99A16` used for lines only.
The third part is the wording: the exact and illustrative scope statements
are copied from the web pages without weakening, including the Virasoro
status statement and its revision rule.

The acceptance test for the port is the test-vector table below. Every
value is produced by `sim-core.js` and checked by `sim-core.test.js`, and
the Kotlin implementation must reproduce each value to within 1e-12.

| Quantity | Value |
|---|---|
| w(0.5 + i) | −0.6 + 0.8i, with \|w\| = 1 |
| w(0.25) | 1/3, interior |
| w(0.75) | 3, exterior |
| w(1) | undefined, the pole |
| log 2 | 0.6931471805599453 |
| log 3 | 1.0986122886681098 |
| log 5 | 1.6094379124341003 |
| A₂ = 2 log 2/√2 | 0.9802581434685472 |
| Visibility at L = 1.2 | primes 2 and 3 visible, prime 5 invisible |
| Visibility at v = L | not visible, because the overlap is zero |
| c, h at τ = 0 | c = 1, h = 0.25 |
| c, h at τ = 1 | c = 13, h = 1.25 |
| c, h at τ = 2.5 | c = 76, h = 6.5 |
| c, h at τ = 5 | c = 301, h = 25.25 |

Accessibility carries over as follows. Sliders and numeric fields are the
primary controls on both platforms, and no action is pointer-only or
touch-only. Canvas content has a text equivalent in the readout table and
in the verdict sentence, which the Android screen exposes as a live region
or its Compose equivalent. Nothing animates on either platform, so reduced
motion is respected by construction.

## Verification

The verification commands are the following, run from this directory.

```bash
node --check sim-core.js
node --check sim-ui.js
node --check disk-shadow.js
node --check prime-window.js
node --check virasoro-modes.js
node --check sim-core.test.js
node sim-core.test.js
cd .. && python3 -m http.server 8137
# then request /, /simulations/disk-shadow.html,
# /simulations/prime-window.html, and /simulations/virasoro-modes.html
```

The unit checks cover the w mapping at known points, the pole, the
classification boundaries and their agreement with |w| against 1, the
shadow identity |w| · |w of the shadow| = 1, the quartet and its collapse
on the critical line, the annihilator rule on both sides of the boundary
and at the boundary itself, the overlap fractions, the coefficient A₂, the
cosine term, and the c and h values with their shadow invariance. The
checks verify the arithmetic of the simulations. They are not proofs of the
mathematics the simulations illustrate, and no page claims otherwise.


## Round 2 additions (2026-12-18)

Three simulations were added in round 2. The general-dimension shadow
simulation explores the map \u0394 \u21a6 d \u2212 \u0394 and distinguishes the holomorphic
half-turn from the anti-linear reflection whose fixed line is Re \u0394 = d/2. The
prime sewing weight simulation plots \u03c1\u0304(r) and the finite prime-power cosine
sum across the log 2 onset, and it states plainly that the plotted difference
is defined on the page and is not claimed to be the e_corr weight. The finite
Euler product simulation computes finite products over the first primes for
Re s > 1 and states that the infinite product identity is classical
background, with nothing computed at or left of Re s = 1 and nothing claimed
about zeros. Each simulation is self-contained, computes the actual
mathematics, and is never presented as a proof.
