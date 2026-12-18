# YorkVolumeReduction

*Module `GppVerify/GeneralRelativity/YorkVolumeReduction.lean` · topic GeneralRelativity · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Proves, for a symplectic form with York moment-map identity ω(y,x)=c·dV(x), c≠0, that the York vector is null on an admissible variation space exactly when every admissible variation has dV=0. It does not prove York flow must be quotiented physically.

## Why it matters

Fixed volume appears as a necessary condition for this reduction, not as an assumption.

## Provenance

- Label: `gpp-native-novel`
- Note: Linearized necessity/sufficiency is presented as a new exact theorem in the source; priority audit pending.
- Authors: Daniel Toupin / Golden Physics Project

## Citations

- Toupin, D. (year unknown), The Volume Constraint in Entanglement Equilibrium (cited in module header); arXiv/DOI unknown

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppYorkReduction.york_horizontal_iff_fixed_volume` (proved): `theorem york_horizontal_iff_fixed_volume (hc : c ≠ 0) (hYork : ∀ z, omega y z = c * dV z) (x : E) : omega y x = 0 ↔ dV x = 0`
- `GppYorkReduction.reduction_domain_forces_fixed_volume` (proved): `theorem reduction_domain_forces_fixed_volume (hc : c ≠ 0) (hYork : ∀ z, omega y z = c * dV z) (W : Submodule ℝ E) (hnull : ∀ x ∈ W, omega y x = 0) : W ≤ LinearMap.ker dV`
- `GppYorkReduction.york_reduction_iff_volume_level` (proved): `theorem york_reduction_iff_volume_level (hc : c ≠ 0) (hYork : ∀ z, omega y z = c * dV z) (W : Submodule ℝ E) : (∀ x ∈ W, omega y x = 0) ↔ W ≤ LinearMap.ker dV`
- `GppYorkReduction.nontrivial_volume_excludes_global_york_null` (proved): `theorem nontrivial_volume_excludes_global_york_null (hc : c ≠ 0) (hYork : ∀ z, omega y z = c * dV z) (x : E) (hvol : dV x ≠ 0) : omega y x ≠ 0`
- `GppYorkReduction.no_unconstrained_york_reduction` (proved): `theorem no_unconstrained_york_reduction (hc : c ≠ 0) (hYork : ∀ z, omega y z = c * dV z) (x : E) (hvol : dV x ≠ 0) : ¬ (∀ z : E, omega y z = 0)`
- `GppYorkReduction.york_form_representative_invariant` (proved): `theorem york_form_representative_invariant (B : E →ₗ[ℝ] E →ₗ[ℝ] ℝ) (hskew : ∀ x z, B x z = -(B z x)) (hMoment : ∀ z, B y z = c * dV z) (x z : E) (hx : dV x = 0) (hz : dV z = 0) (hy : dV y = 0) (a b : ℝ) : B (x + a • y) (z + b • y) = B x z`
- `GppYorkReduction.york_generator_preserves_volume` (proved): `theorem york_generator_preserves_volume (B : E →ₗ[ℝ] E →ₗ[ℝ] ℝ) (hskew : ∀ x z, B x z = -(B z x)) (hc : c ≠ 0) (hMoment : ∀ z, B y z = c * dV z) : dV y = 0`
- `GppYorkReduction.york_quotient_pairing_well_defined` (proved): `theorem york_quotient_pairing_well_defined (B : E →ₗ[ℝ] E →ₗ[ℝ] ℝ) (hskew : ∀ x z, B x z = -(B z x)) (hc : c ≠ 0) (hMoment : ∀ z, B y z = c * dV z) (x z : E) (hx : dV x = 0) (hz : dV z = 0) (a b : ℝ) : B (x + a • y) (z + b • y) = B x z`
- `GppYorkReduction.adm_york_null_forces_fixed_volume` (proved): `theorem adm_york_null_forces_fixed_volume (c : ℝ) (hc : c ≠ 0) (weight : Fin N → ℝ) (invMetric dh : Fin N → Fin M → Fin M → ℝ) (hnull : GppYorkVolume.canonicalMomentumPair (GppYorkVolume.yorkMomentum c weight invMetric) dh = 0) : GppYorkVolume.volumeTangent weight invMetric dh = 0`
- `GppYorkReduction.adm_fixed_volume_implies_york_null` (proved): `theorem adm_fixed_volume_implies_york_null (c : ℝ) (weight : Fin N → ℝ) (invMetric dh : Fin N → Fin M → Fin M → ℝ) (hvol : GppYorkVolume.volumeTangent weight invMetric dh = 0) : GppYorkVolume.canonicalMomentumPair (GppYorkVolume.yorkMomentum c weight invMetric) dh = 0`

Declarations in module at pin: 10 (10 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
