# DigammaGaussSeries

*Module `GppVerify/Upstream/DigammaGaussSeries.lean` · topic Upstream · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Proves Gauss's series for digamma off the poles and a lower bound for Re ψ on vertical lines, supplying a representation Mathlib's digamma file lists as TODO.

## Why it matters

Digamma control on vertical lines feeds Archimedean-factor estimates.

## Provenance

- Label: `classical-transcribed`
- Note: Classical Gauss series; vertical bound formalized here.
- Authors: unknown (audit pending)

## Citations

- Gauss, C. F. (year/title unknown from source), digamma series
- Mathlib, Mathlib/Analysis/SpecialFunctions/Gamma/Digamma.lean TODO (cited in header)

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `Real.log_Gamma_add_one` (proved): `lemma log_Gamma_add_one {x : ℝ} (hx : 0 < x) : (log ∘ Gamma) (x + 1) = (log ∘ Gamma) x + log x`
- `Real.differentiableAt_log_Gamma` (proved): `lemma differentiableAt_log_Gamma {x : ℝ} (hx : 0 < x) : DifferentiableAt ℝ (log ∘ Gamma) x`
- `Real.deriv_log_Gamma_add_one` (proved): `lemma deriv_log_Gamma_add_one {x : ℝ} (hx : 0 < x) : deriv (log ∘ Gamma) (x + 1) = deriv (log ∘ Gamma) x + 1 / x`
- `Real.deriv_log_Gamma_add_nat` (proved): `lemma deriv_log_Gamma_add_nat {x : ℝ} (hx : 0 < x) (n : ℕ) : deriv (log ∘ Gamma) (x + n) = deriv (log ∘ Gamma) x + ∑ k ∈ Finset.range n, 1 / (x + k)`
- `Real.deriv_log_Gamma_bounds` (proved): `lemma deriv_log_Gamma_bounds {y : ℝ} (hy : 1 < y) : log (y - 1) ≤ deriv (log ∘ Gamma) y ∧ deriv (log ∘ Gamma) y ≤ log y`
- `Real.tendsto_log_add_sub_sum_inv` (proved): `theorem tendsto_log_add_sub_sum_inv {x : ℝ} (hx : 0 < x) : Tendsto (fun n : ℕ => log (x + n) - ∑ k ∈ Finset.range n, 1 / (x + k)) atTop (𝓝 (deriv (log ∘ Gamma) x))`
- `Complex.DigammaGauss.natCast_add_one_ne_zero` (proved): `lemma natCast_add_one_ne_zero (n : ℕ) : ((n : ℂ) + 1) ≠ 0`
- `Complex.DigammaGauss.norm_natCast_add_one` (proved): `lemma norm_natCast_add_one (n : ℕ) : ‖((n : ℂ) + 1)‖ = (n : ℝ) + 1`
- `Complex.DigammaGauss.term_eq` (proved): `lemma term_eq {s : ℂ} {n : ℕ} (h : (n : ℂ) + 1 + s ≠ 0) : term s n = s / (((n : ℂ) + 1) * ((n : ℂ) + 1 + s))`
- `Complex.DigammaGauss.norm_lower` (proved): `lemma norm_lower {R : ℝ} {w : ℂ} {k : ℕ} (hw : ‖w‖ ≤ R) (hk : 2 * R ≤ k) : ((k : ℝ) + 1) / 2 ≤ ‖(k : ℂ) + 1 + w‖`
- `Complex.DigammaGauss.ne_zero_of_norm_le` (proved): `lemma ne_zero_of_norm_le {R : ℝ} {w : ℂ} {k : ℕ} (hw : ‖w‖ ≤ R) (hk : 2 * R ≤ k) : (k : ℂ) + 1 + w ≠ 0`
- `Complex.DigammaGauss.norm_term_le` (proved): `lemma norm_term_le {R : ℝ} {w : ℂ} {k : ℕ} (hw : ‖w‖ ≤ R) (hk : 2 * R ≤ k) : ‖term w k‖ ≤ 2 * R / ((k : ℝ) + 1) ^ 2`
- `Complex.DigammaGauss.summable_one_div_add_one_sq` (proved): `lemma summable_one_div_add_one_sq : Summable (fun n : ℕ => 1 / ((n : ℝ) + 1) ^ 2)`
- `Complex.DigammaGauss.summable_term` (proved): `lemma summable_term (s : ℂ) : Summable (term s)`

Declarations in module at pin: 45 (39 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
