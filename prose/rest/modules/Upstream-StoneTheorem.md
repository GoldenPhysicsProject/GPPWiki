# StoneTheorem

*Module `GppVerify/Upstream/StoneTheorem.lean` · topic Upstream · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Formalizes Stone's theorem: a strongly continuous one-parameter unitary group on a complex Hilbert space has a self-adjoint generator, defined as a linear partial map on its differentiability domain.

## Why it matters

Self-adjoint generators are the rigorous form of one-parameter unitary dynamics.

## Provenance

- Label: `classical-transcribed`
- Note: Classical theorem, formalized for upstreaming; Mathlib-gap status per directory purpose.
- Authors: unknown (audit pending)

## Citations

- Stone, M. H. (year/title unknown from source), Stone's theorem

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `StronglyContinuousUnitaryGroup.map_zero` (proved): `theorem map_zero (x : E) : U 0 x = x`
- `StronglyContinuousUnitaryGroup.map_add` (proved): `theorem map_add (s t : ℝ) (x : E) : U (s + t) x = U s (U t x)`
- `StronglyContinuousUnitaryGroup.comm` (proved): `theorem comm (s t : ℝ) (x : E) : U s (U t x) = U t (U s x)`
- `StronglyContinuousUnitaryGroup.continuous` (proved): `theorem continuous (x : E) : Continuous fun t => U t x`
- `StronglyContinuousUnitaryGroup.norm_map` (proved): `theorem norm_map (t : ℝ) (x : E) : ‖U t x‖ = ‖x‖`
- `StronglyContinuousUnitaryGroup.inner_map` (proved): `theorem inner_map (t : ℝ) (x y : E) : ⟪U t x, U t y⟫_ℂ = ⟪x, y⟫_ℂ`
- `StronglyContinuousUnitaryGroup.mem_domain` (proved): `theorem mem_domain {x : E} : x ∈ U.domain ↔ ∃ y, HasDerivAt (fun t => U t x) y 0`
- `StronglyContinuousUnitaryGroup.hasDerivAt_dU` (proved): `theorem hasDerivAt_dU {x : E} (hx : x ∈ U.domain) : HasDerivAt (fun t => U t x) (U.dU x) 0`
- `StronglyContinuousUnitaryGroup.dU_add` (proved): `theorem dU_add {x y : E} (hx : x ∈ U.domain) (hy : y ∈ U.domain) : U.dU (x + y) = U.dU x + U.dU y`
- `StronglyContinuousUnitaryGroup.dU_smul` (proved): `theorem dU_smul (c : ℂ) {x : E} (hx : x ∈ U.domain) : U.dU (c • x) = c • U.dU x`
- `StronglyContinuousUnitaryGroup.generator_domain` (proved): `theorem generator_domain : U.generator.domain = U.domain`
- `StronglyContinuousUnitaryGroup.generator_apply` (proved): `theorem generator_apply (x : U.domain) : U.generator x = (-Complex.I) • U.dU x`
- `StronglyContinuousUnitaryGroup.hasDerivAt_generator` (proved): `theorem hasDerivAt_generator (x : U.domain) : HasDerivAt (fun t => U t x) (Complex.I • U.generator x) 0`
- `StronglyContinuousUnitaryGroup.hasDerivAt_orbit` (proved): `theorem hasDerivAt_orbit {x : E} (hx : x ∈ U.domain) (t : ℝ) : HasDerivAt (fun s => U s x) (U t (U.dU x)) t`

Declarations in module at pin: 48 (39 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
