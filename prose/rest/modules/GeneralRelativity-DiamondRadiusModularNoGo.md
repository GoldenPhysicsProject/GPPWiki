# DiamondRadiusModularNoGo

*Module `GppVerify/GeneralRelativity/DiamondRadiusModularNoGo.lean` · topic GeneralRelativity · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Shows time-reflection oddness of the conformal factor and radial flow holds at every diamond radius while midpoint volume 4πR³/3 varies, so modular/time-reflection symmetry alone does not fix diamond size.

## Why it matters

It blocks a size-fixing argument that uses symmetry alone and names the extra hypothesis needed.

## Provenance

- Label: `falsifier-nogo`
- Note: No-go at geometric/finite-model scope; CFT modular theory is not asserted as a Lean theorem.
- Authors: unknown (audit pending)

## Citations

- Casini–Huerta–Myers, exact CFT ball modular Hamiltonian (year/title/arXiv unknown from source)

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppDiamondRadiusNoGo.flow_time_odd` (proved): `theorem flow_time_odd (R t r : ℝ) : radialFlow R (-t) r = -radialFlow R t r`
- `GppDiamondRadiusNoGo.conformal_factor_time_odd` (proved): `theorem conformal_factor_time_odd (R t : ℝ) : alpha R (-t) = -alpha R t`
- `GppDiamondRadiusNoGo.conformal_factor_zero_midpoint` (proved): `theorem conformal_factor_zero_midpoint (R : ℝ) : alpha R 0 = 0`
- `GppDiamondRadiusNoGo.radial_flow_zero_midpoint` (proved): `theorem radial_flow_zero_midpoint (R r : ℝ) : radialFlow R 0 r = 0`
- `GppDiamondRadiusNoGo.volume_radius_one_vs_two` (proved): `theorem volume_radius_one_vs_two : ballVolume 1 ≠ ballVolume 2`
- `GppDiamondRadiusNoGo.radial_volume_response_positive` (proved): `theorem radial_volume_response_positive (R : ℝ) (hR : 0 < R) : 0 < radialVolumeResponse R`
- `GppDiamondRadiusNoGo.radial_volume_response_nonzero` (proved): `theorem radial_volume_response_nonzero (R : ℝ) (hR : 0 < R) : radialVolumeResponse R ≠ 0`
- `GppDiamondRadiusNoGo.phase_quotient_does_not_fix_radius` (proved): `theorem phase_quotient_does_not_fix_radius : ∃ (dp : Fin 2 → ℝ) (R : ℝ), (∑ i, dp i) = 0 ∧ dp 0 ≠ 0 ∧ 0 < R ∧ radialVolumeResponse R ≠ 0`

Declarations in module at pin: 12 (8 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
