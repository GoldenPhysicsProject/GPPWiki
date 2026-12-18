# EcorrNoConstantWeight

*Module `GppVerify/RiemannHypothesis/EcorrNoConstantWeight.lean`, namespace `GppEcorrNoConstant`.*

**Provenance:** `falsifier-nogo` — GPP-native constant-weight refutation on the whole pole-killed class.

**Aliases / search terms:** no constant celestial weight, constant weight refuted


## Purpose

`common_form` (`PacketPairingWeilForm`) writes both pairings on the pole-killed window class as `(1/2π) ∫ w(t) ‖f̂(t)‖² dt`: the celestial packet pairing with the **constant** weight `(2π)² c_χ`, the zero sum with `ρ̄(t) = Re ψ(¼ + it/2) − log π`. The identity of the two pairings on the whole class is therefore the hypothesis `H_C` of `density_annihilator_two_moments` (`PairingDensityAssembly`) with `D = C − ρ̄`.

## Place in the whole

This module proves that no constant celestial weight works on the whole pole-killed window class.

## Main results

- `GppEcorrNoConstant.measurable_D` — `theorem measurable_D (C : ℝ) : Measurable (D C)`
- `GppEcorrNoConstant.polyBdd_D` — `theorem polyBdd_D (C : ℝ) : PolyBdd (D C)`
- `GppEcorrNoConstant.integrable_D_re` — `theorem integrable_D_re (C : ℝ) {φ : ℝ → ℝ} (hφ : IsTestFunction φ) : Integrable (fun t : ℝ => D C t * (hline φ t).re)`
- `GppEcorrNoConstant.exists_combination` — `theorem exists_combination {R : ℝ} (T m₁ m₂ : V R →ₗ[ℝ] ℝ) (h : ∀ φ : V R, m₁ φ = 0 → m₂ φ = 0 → T φ = 0) : ∃ A B : ℝ, ∀ φ : V R, T φ = A * m₁ φ + B * m₂ φ`
- `GppEcorrNoConstant.abs_pair_le` — `theorem abs_pair_le (R : ℝ) {g : ℝ → ℝ} (hg : Continuous g) : ∃ B : ℝ, 0 ≤ B ∧ ∀ φ : V R, |pairWith R g hg φ| ≤ B * ∫ x : ℝ, |φ.1 x|`
- `GppEcorrNoConstant.isTestFunction_scaled` — `theorem isTestFunction_scaled {g : ℝ → ℝ} (hg : IsTestFunction g) {lam : ℝ} (hlam : 0 < lam) : IsTestFunction (scaled g lam)`
- `GppEcorrNoConstant.hline_scaled` — `theorem hline_scaled {g : ℝ → ℝ} {lam : ℝ} (hlam : 0 < lam) (t : ℝ) : hline (scaled g lam) t = hline g (lam * t)`
- `GppEcorrNoConstant.integral_abs_scaled` — `theorem integral_abs_scaled (g : ℝ → ℝ) {lam : ℝ} (hlam : 0 < lam) : ∫ x : ℝ, |scaled g lam x| = ∫ x : ℝ, |g x|`
- `GppEcorrNoConstant.rho_one_support` — `theorem rho_one_support : Function.support (rho 1 one_pos) = Metric.ball (0 : ℝ) 1`
- `GppEcorrNoConstant.integral_rho_sq_pos` — `theorem integral_rho_sq_pos : 0 < ∫ u : ℝ, rho 1 one_pos u ^ 2`
- `GppEcorrNoConstant.autocorr_rho_eq_zero` — `theorem autocorr_rho_eq_zero {x : ℝ} (hx : 2 ≤ |x|) : autocorr (rho 1 one_pos) x = 0`
- `GppEcorrNoConstant.no_constant_celestial_weight` — `theorem no_constant_celestial_weight (C : ℝ) {L : ℝ} (hL : 0 < L) (H : ∀ f : ℝ → ℝ, IsTestFunction f → (∀ y : ℝ, L / 2 < |y| → f y = 0) → spectralTransform f 1 = 0 → spectralTransform f 0 = 0 → ∫ t : ℝ, (C - rhoBar t) * ‖hline f t‖ ^ 2 = 0)`


## Citations

- Daniel Toupin (2026), *s = Δ: The Riemann CFT*. Its relation to this article is e_corr programme. Unpublished GPP preprint (v12 at 2026-12-16 record); arXiv/DOI unknown — audit flag.

## Reading path

[s = Δ](../concepts/s-equals-delta.md) · [e_corr sewing identity](../concepts/e-corr-sewing-identity.md) · [COVERAGE](../COVERAGE.md)

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (fetched via GitHub API, 2026-12-18). Lean names verified against that tree.*
