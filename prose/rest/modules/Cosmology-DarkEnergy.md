# DarkEnergy

*Module `GppVerify/Cosmology/DarkEnergy.lean` · topic Cosmology · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Proves elementary shadow-duality algebra (ι(t)=1/t involution, log negation, self-dual point) and equation-of-state arithmetic such as the w=−1/3 acceleration threshold and phantom crossing at f=1/3. The T-boundary derivation of w(a) is not among the proved theorems.

## Why it matters

It distinguishes proved threshold arithmetic from the unformalized boundary derivation.

## Provenance

- Label: `gpp-native-novel`
- Note: Framework is Daniel's; proved content is algebra/arithmetic at stated scope.
- Authors: Daniel Toupin / Golden Physics Project

## Citations

- Toupin, D. (year unknown), Dark Energy from T-Boundary Enforcement and Conformal Self-Lensing (dark_energy_full2.tex); arXiv/DOI unknown

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppDarkEnergy.shadow_t_duality_involution` (proved): `theorem shadow_t_duality_involution (t : ℝ) (ht : t ≠ 0) : (1 : ℝ) / (1 / t) = t`
- `GppDarkEnergy.shadow_self_dual_point` (proved): `theorem shadow_self_dual_point : (1 : ℝ) / 1 = 1`
- `GppDarkEnergy.shadow_reflects_scale` (proved): `theorem shadow_reflects_scale (t : ℝ) (ht : t > 1) : (1 : ℝ) / t < 1`
- `GppDarkEnergy.shadow_log_negation` (proved): `theorem shadow_log_negation (t : ℝ) : Real.log (1 / t) = -Real.log t`
- `GppDarkEnergy.shadow_dimension_involution` (proved): `theorem shadow_dimension_involution (Δ : ℝ) : 2 - (2 - Δ) = Δ`
- `GppDarkEnergy.weyl_fermion_decomp` (proved): `theorem weyl_fermion_decomp : (36 : ℕ) + 12 = 48`
- `GppDarkEnergy.three_gen_conformally_coupled` (proved): `theorem three_gen_conformally_coupled : (48 : ℕ) / 16 = 3`
- `GppDarkEnergy.dark_energy_acceleration_threshold` (proved): `theorem dark_energy_acceleration_threshold : (-1 : ℝ) / 3 = -(1/3)`
- `GppDarkEnergy.de_constant_growth` (proved): `theorem de_constant_growth (f : ℝ) : -2/3 - f - 2/3 * 0 = -(2/3) - f`
- `GppDarkEnergy.phantom_crossing_condition` (proved): `theorem phantom_crossing_condition (f : ℝ) : -(2 : ℝ)/3 - f = -1 ↔ f = 1/3`
- `GppDarkEnergy.cpl_at_present` (proved): `theorem cpl_at_present (w0 wa : ℝ) : w0 + wa * (1 - 1) = w0`

Declarations in module at pin: 11 (11 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
