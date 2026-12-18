# VolumeConstraintEntanglement

*Module `GppVerify/GeneralRelativity/VolumeConstraintEntanglement.lean` · topic GeneralRelativity · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Formalizes the exact algebraic core of the volume-constraint/entanglement-equilibrium argument with every hypothesis named; the Einstein/conformal-Killing Ricci identity is a geometric input, not deduced from an undeclared connection.

## Why it matters

It isolates what entanglement equilibrium needs from geometry before any physical conclusion is drawn.

## Provenance

- Label: `gpp-native-novel`
- Note: Volume-constraint framing is Daniel's; proved content is conditional on the named geometric inputs.
- Authors: Daniel Toupin / Golden Physics Project

## Citations

- Toupin, D. (2026-10-16), Volume constraint and entanglement equilibrium: formalized exact core (module header); arXiv/DOI unknown

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppVolumeConstraint.normalized_state_scalar_invisible` (proved): `theorem normalized_state_scalar_invisible (dp K : Fin n → ℝ) (c : ℝ) (hzero : ∑ i, dp i = 0) : stateResponse dp (fun i => K i + c) = stateResponse dp K`
- `GppVolumeConstraint.normalized_operator_scalar_visible` (proved): `theorem normalized_operator_scalar_visible (p dK : Fin n → ℝ) (c : ℝ) (hone : ∑ i, p i = 1) : (∑ i, p i * (dK i + c)) = (∑ i, p i * dK i) + c`
- `GppVolumeConstraint.vacuum_shift` (proved): `theorem vacuum_shift (einstein lambda metric stress q : ℝ) : einstein + lambda * metric = stress ↔ einstein + (lambda - q) * metric = stress - q * metric`
- `GppVolumeConstraint.volume_multiplier_nonzero` (proved): `theorem volume_multiplier_nonzero (eta ell : ℝ) (heta : eta ≠ 0) (hell : ell ≠ 0) : -(eta * (2 / ell)) ≠ 0`
- `GppVolumeConstraint.ricci_trace_wave` (proved): `theorem ricci_trace_wave (d R alpha lap : ℝ) (hd1 : d - 1 ≠ 0) (htrace : (d - 2) * lap + d * lap = -(2 * R) * alpha) : lap = -(R / (d - 1)) * alpha`
- `GppVolumeConstraint.einstein_ricci_identity_concircular` (proved): `theorem einstein_ricci_identity_concircular {n : ℕ} (d R alpha lap : ℝ) (g hess : Fin n → Fin n → ℝ) (hd : d ≠ 0) (hd1 : d - 1 ≠ 0) (hd2 : d - 2 ≠ 0) (hwave : lap = -(R / (d - 1)) * alpha) (hRicci : ∀ i j, (d - 2) * hess i j + g i j * lap = -(2 * R / d) * alpha * g i j) : ∀ i j, hess i j = -(R / (d * (d - 1))) * alpha * g i j`
- `GppVolumeConstraint.fixed_volume_area_deficit` (proved): `theorem fixed_volume_area_deficit (d Q : ℝ) (hd1 : d - 1 ≠ 0) (hdplus : d + 1 ≠ 0) : -Q / (6 * (d - 1)) - (d - 2) * (-Q / (6 * (d - 1) * (d + 1))) = -Q / (2 * (d^2 - 1))`
- `GppVolumeConstraint.area_admixture_residual` (proved): `theorem area_admixture_residual (d a b : ℝ) (hd1 : d - 1 ≠ 0) (hdplus : d + 1 ≠ 0) : (d - 1) * (d + 1) * (a / (6 * (d - 1)) + b / (6 * (d + 1))) - (a * (d - 2) + b * (d - 1)) / 6 = a / 2`
- `GppVolumeConstraint.radius_factor_4d` (proved): `theorem radius_factor_4d : (3 : ℝ) / (4 + 1) = 3 / 5`
- `GppVolumeConstraint.frozen_weight_factor_4d` (proved): `theorem frozen_weight_factor_4d : (3 * (4 : ℝ) * (4 + 3)) / (2 * (4 + 1) * (3 * 4 - 1)) = 42 / 55`
- `GppVolumeConstraint.thermal_fisher_cancellation` (proved): `theorem thermal_fisher_cancellation (lam : ℝ) (hsinh : Real.sinh (Real.pi * lam) ≠ 0) : GppCausalDiamondFisher.klDensity lam * GppCausalDiamondFisher.bwFisherKernel lam = (2 / Real.pi) * lam ^ 2`
- `GppVolumeConstraint.cubic_model` (proved): `theorem cubic_model (lam c rho : ℝ) (hrho : rho = (2 / Real.pi) * lam ^ 2) : rho * lam * c = (2 / Real.pi) * lam ^ 3 * c`
- `GppVolumeConstraint.stationarity_selects_volume_tangent` (proved): `theorem stationarity_selects_volume_tangent {E : Type*} [AddCommGroup E] [Module ℝ E] (F V : E →ₗ[ℝ] ℝ) (w : E) (hw : F w = 1) (C : ℝ) (hC : C ≠ 0) (hstat : ∀ x, F x = 0 → C * V x = 0) : V = (V w) • F`

Declarations in module at pin: 14 (13 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
