# LandauLaplace

*Module `GppVerify/Analysis/LandauLaplace.lean` · topic Analysis · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Proves Landau's theorem for Laplace transforms of nonnegative integrands: analyticity at the abscissa forces convergence beyond it, with moment power series to the right of the abscissa. Companion to Dirichlet-series and power-series versions.

## Why it matters

It converts a one-sided lower bound into exclusion of zeros to the right, under its named hypothesis.

## Provenance

- Label: `classical-transcribed`
- Note: Classical Landau theorem, formalized here.
- Authors: Daniel Toupin / Golden Physics Project, with Claude Code assistance

## Citations

- Landau, E. (year/title unknown from source), Landau's theorem for Laplace transforms

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppLandauLaplace.iteratedDeriv_eq_of_hasFPowerSeriesAt` (proved): `lemma iteratedDeriv_eq_of_hasFPowerSeriesAt {F G : ℂ → ℂ} {x : ℂ} {a : ℕ → ℂ} (hG : HasFPowerSeriesAt G (FormalMultilinearSeries.ofScalars ℂ a) x) (hFG : F =ᶠ[nhds x] G) (k : ℕ) : iteratedDeriv k F x = (k ! : ℂ) * a k`
- `GppLandauLaplace.summable_of_nonneg_coeffs` (proved): `theorem summable_of_nonneg_coeffs {F G : ℂ → ℂ} {x : ℝ} {R : ℝ} {c : ℕ → ℝ} (hG : HasFPowerSeriesAt G (FormalMultilinearSeries.ofScalars ℂ (fun k => ((-1 : ℂ) ^ k * c k))) (x : ℂ)) (hFG : F =ᶠ[nhds (x : ℂ)] G) (hF : DifferentiableOn ℂ F (Metric.ball (x : ℂ) R)) {ρ : ℝ} (hρ0 : 0 ≤ ρ) (hρ : ρ < R) : Summable fun k => c k * ρ ^ k`
- `GppLandauLaplace.hasSum_exp_real` (proved): `lemma hasSum_exp_real (a : ℝ) : HasSum (fun n : ℕ => a ^ n / n !) (Real.exp a)`
- `GppLandauLaplace.hasSum_exp_complex` (proved): `lemma hasSum_exp_complex (a : ℂ) : HasSum (fun n : ℕ => a ^ n / n !) (Complex.exp a)`
- `GppLandauLaplace.meas_moment` (proved): `lemma meas_moment {g : ℝ → ℝ} (hgm : Measurable g) (x : ℝ) (n : ℕ) : Measurable fun t : ℝ => t ^ n * g t * Real.exp (-x * t)`
- `GppLandauLaplace.lintegral_shift_eq_tsum` (proved): `theorem lintegral_shift_eq_tsum {g : ℝ → ℝ} (hg : ∀ t, 0 ≤ g t) (hgm : Measurable g) (x ρ : ℝ) (hρ : 0 ≤ ρ) : ∫⁻ t in Ioi 0, ENNReal.ofReal (g t * Real.exp (-(x - ρ) * t)) = ∑' n : ℕ, ENNReal.ofReal (ρ ^ n / n !) * ∫⁻ t in Ioi 0, ENNReal.ofReal (t ^ n * g t * Real.exp (-x * t))`
- `GppLandauLaplace.tsum_moment_lt_top` (proved): `theorem tsum_moment_lt_top {g : ℝ → ℝ} (hg : ∀ t, 0 ≤ g t) (hgm : Measurable g) {x' x ρ : ℝ} (hρ : 0 ≤ ρ) (hxρ : x' ≤ x - ρ) (hfin : ∫⁻ t in Ioi 0, ENNReal.ofReal (g t * Real.exp (-x' * t)) < ⊤) : ∑' n : ℕ, ENNReal.ofReal (ρ ^ n / n !) * ∫⁻ t in Ioi 0, ENNReal.ofReal (t ^ n * g t * Real.exp (-x * t)) < ⊤`
- `GppLandauLaplace.lintegral_moment_lt_top` (proved): `theorem lintegral_moment_lt_top {g : ℝ → ℝ} (hg : ∀ t, 0 ≤ g t) (hgm : Measurable g) {x' x : ℝ} (hx : x' < x) (hfin : ∫⁻ t in Ioi 0, ENNReal.ofReal (g t * Real.exp (-x' * t)) < ⊤) (n : ℕ) : ∫⁻ t in Ioi 0, ENNReal.ofReal (t ^ n * g t * Real.exp (-x * t)) < ⊤`
- `GppLandauLaplace.integrableOn_moment` (proved): `theorem integrableOn_moment {g : ℝ → ℝ} (hg : ∀ t, 0 ≤ g t) (hgm : Measurable g) {x' x : ℝ} (hx : x' < x) (hfin : ∫⁻ t in Ioi 0, ENNReal.ofReal (g t * Real.exp (-x' * t)) < ⊤) (n : ℕ) : IntegrableOn (fun t : ℝ => t ^ n * g t * Real.exp (-x * t)) (Ioi 0)`
- `GppLandauLaplace.moment_nonneg` (proved): `lemma moment_nonneg {g : ℝ → ℝ} (hg : ∀ t, 0 ≤ g t) (x : ℝ) (n : ℕ) : 0 ≤ moment g x n`
- `GppLandauLaplace.ofReal_moment` (proved): `theorem ofReal_moment {g : ℝ → ℝ} (hg : ∀ t, 0 ≤ g t) (hgm : Measurable g) {x' x : ℝ} (hx : x' < x) (hfin : ∫⁻ t in Ioi 0, ENNReal.ofReal (g t * Real.exp (-x' * t)) < ⊤) (n : ℕ) : ENNReal.ofReal (moment g x n) = ∫⁻ t in Ioi 0, ENNReal.ofReal (t ^ n * g t * Real.exp (-x * t))`
- `GppLandauLaplace.summable_moment` (proved): `theorem summable_moment {g : ℝ → ℝ} (hg : ∀ t, 0 ≤ g t) (hgm : Measurable g) {x' x ρ : ℝ} (hx : x' < x) (hρ : 0 ≤ ρ) (hxρ : x' ≤ x - ρ) (hfin : ∫⁻ t in Ioi 0, ENNReal.ofReal (g t * Real.exp (-x' * t)) < ⊤) : Summable fun n : ℕ => ρ ^ n / n ! * moment g x n`
- `GppLandauLaplace.hasSum_kernel` (proved): `lemma hasSum_kernel (g : ℝ → ℝ) (x : ℝ) (y : ℂ) (t : ℝ) : HasSum (fun n : ℕ => (-y) ^ n / n ! * (((t ^ n * g t * Real.exp (-x * t)) : ℝ) : ℂ)) ((g t : ℂ) * Complex.exp (-((x : ℂ) + y) * t))`
- `GppLandauLaplace.hasFPowerSeriesAt_laplace` (proved): `theorem hasFPowerSeriesAt_laplace {g : ℝ → ℝ} (hg : ∀ t, 0 ≤ g t) (hgm : Measurable g) {x' x : ℝ} (hx : x' < x) (hfin : ∫⁻ t in Ioi 0, ENNReal.ofReal (g t * Real.exp (-x' * t)) < ⊤) : HasFPowerSeriesAt (laplace g) (FormalMultilinearSeries.ofScalars ℂ (coeff g x)) (x : ℂ)`

Declarations in module at pin: 19 (16 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
