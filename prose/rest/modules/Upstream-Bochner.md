# Bochner

*Module `GppVerify/Upstream/Bochner.lean` · topic Upstream · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Formalizes Bochner's theorem on ℝ: a continuous positive-definite function is the characteristic function of a unique finite measure, with integral-positivity and Gaussian-modulation consequences.

## Why it matters

Positive-definite functions and finite measures are in exact correspondence via Fourier transform.

## Provenance

- Label: `classical-transcribed`
- Note: Classical theorem, formalized for upstreaming.
- Authors: unknown (audit pending)

## Citations

- Bochner, S. (year/title unknown from source), Bochner's theorem

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `Complex.IsPositiveDefinite.integrable_kernel_right` (proved): `theorem integrable_kernel_right (hφ : IsPositiveDefinite φ) (hφc : Continuous φ) {g : ℝ → ℂ} (hgi : Integrable g) (x : ℝ) : Integrable (fun y => conj (g x) * g y * φ (x - y))`
- `Complex.IsPositiveDefinite.integral_integral_nonneg` (proved): `theorem integral_integral_nonneg (hφ : IsPositiveDefinite φ) (hφc : Continuous φ) {g : ℝ → ℂ} (hg : Continuous g) (hgi : Integrable g) : 0 ≤ ∫ x, ∫ y, conj (g x) * g y * φ (x - y)`
- `Complex.IsPositiveDefinite.integrable_autocorr_kernel` (proved): `theorem integrable_autocorr_kernel (hφ : IsPositiveDefinite φ) (hφc : Continuous φ) {g : ℝ → ℂ} (hg : Continuous g) (hgi : Integrable g) : Integrable (Function.uncurry fun x u => conj (g x) * g (x - u) * φ u) (volume.prod volume)`
- `Complex.IsPositiveDefinite.integral_autocorr_mul_nonneg` (proved): `theorem integral_autocorr_mul_nonneg (hφ : IsPositiveDefinite φ) (hφc : Continuous φ) {g : ℝ → ℂ} (hg : Continuous g) (hgi : Integrable g) : 0 ≤ ∫ u, (∫ x, conj (g x) * g (x - u)) * φ u`
- `Complex.continuous_gaussChar` (proved): `theorem continuous_gaussChar (a ξ : ℝ) : Continuous (gaussChar a ξ)`
- `Complex.integrable_gaussChar` (proved): `theorem integrable_gaussChar {a : ℝ} (ha : 0 < a) (ξ : ℝ) : Integrable (gaussChar a ξ)`
- `Complex.integral_conj_gaussChar_mul` (proved): `theorem integral_conj_gaussChar_mul {a : ℝ} (ha : 0 < a) (ξ u : ℝ) : ∫ x, conj (gaussChar a ξ x) * gaussChar a ξ (x - u) = ((π : ℂ) / (4 * a)) ^ (1 / 2 : ℂ) * cexp (-(a : ℂ) * u ^ 2 - 2 * π * ξ * I * u)`
- `Complex.IsPositiveDefinite.fourier_gaussian_mul_nonneg` (proved): `theorem fourier_gaussian_mul_nonneg (hφ : IsPositiveDefinite φ) (hφc : Continuous φ) {a : ℝ} (ha : 0 < a) (ξ : ℝ) : 0 ≤ 𝓕 (fun u : ℝ => cexp (-(a : ℂ) * u ^ 2) * φ u) ξ`
- `Real.tendsto_integral_cexp_sq_smul_fourier` (proved): `theorem tendsto_integral_cexp_sq_smul_fourier {f : ℝ → ℂ} (hf : Integrable f) (h0 : ContinuousAt f 0) : Tendsto (fun c : ℝ => ∫ w : ℝ, cexp (-c⁻¹ * ‖w‖ ^ 2) • 𝓕 f w) atTop (𝓝 (f 0))`
- `Real.continuous_fourier_of_integrable` (proved): `theorem continuous_fourier_of_integrable {f : ℝ → ℂ} (hf : Integrable f) : Continuous (𝓕 f)`
- `Real.norm_fourier_le` (proved): `theorem norm_fourier_le {f : ℝ → ℂ} (w : ℝ) : ‖𝓕 f w‖ ≤ ∫ v, ‖f v‖`
- `Real.integrable_fourier_of_nonneg` (proved): `theorem integrable_fourier_of_nonneg {f : ℝ → ℂ} (hf : Integrable f) (h0 : ContinuousAt f 0) (hpos : ∀ ξ, 0 ≤ 𝓕 f ξ) : Integrable (𝓕 f)`
- `Complex.IsPositiveDefinite.charFun_smul_measure` (proved): `theorem charFun_smul_measure (μ : Measure ℝ) (c : ENNReal) (t : ℝ) : charFun (c • μ) t = (c.toReal : ℂ) * charFun μ t`
- `Complex.IsPositiveDefinite.exists_measure_charFun_damped` (proved): `theorem exists_measure_charFun_damped (hφ : IsPositiveDefinite φ) (hφc : Continuous φ) {a : ℝ} (ha : 0 < a) : ∃ μ : Measure ℝ, IsFiniteMeasure μ ∧ ∀ t : ℝ, charFun μ t = cexp (-(a : ℂ) * ((t / (2 * π) : ℝ) : ℂ) ^ 2) * φ (t / (2 * π))`

Declarations in module at pin: 18 (17 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
