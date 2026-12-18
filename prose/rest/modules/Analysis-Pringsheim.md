# Pringsheim

*Module `GppVerify/Analysis/Pringsheim.lean` · topic Analysis · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Proves the Vivanti–Pringsheim theorem in contrapositive form: a nonnegative-coefficient power series analytic at its radius point R must converge beyond R, so z=R is singular. Not found in Mathlib at the cited pin; upstream candidate.

## Why it matters

Nonnegative coefficients force a singularity on the positive real axis, a one-sided criterion input.

## Provenance

- Label: `classical-transcribed`
- Note: Classical theorem, formalized here.
- Authors: unknown (audit pending)

## Citations

- Pringsheim, A. / Vivanti, G. (years/titles unknown from source), Pringsheim's theorem

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppPringsheim.hasSum_reexpand` (proved): `theorem hasSum_reexpand (ha : ∀ n, 0 ≤ a n) {t : ℝ} (ht : 0 ≤ t) (w : ℂ) (hsum : Summable (fun n => a n * (t + ‖w‖) ^ n)) : HasSum (fun k => (c a t k : ℂ) * w ^ k) (h a (t + w))`
- `GppPringsheim.summable_inner` (proved): `theorem summable_inner (ha : ∀ n, 0 ≤ a n) {t s : ℝ} (ht : 0 ≤ t) (hs : 0 < s) (hsum : Summable (fun n => a n * (t + s) ^ n)) (k : ℕ) : Summable (fun n => (n.choose k : ℝ) * a n * t ^ (n - k))`
- `GppPringsheim.reexpand_ennreal` (proved): `theorem reexpand_ennreal (A : ℕ → ℝ≥0∞) (T P : ℝ≥0∞) : ∑' n, A n * (T + P) ^ n = ∑' k, (∑' n, (n.choose k : ℝ≥0∞) * A n * T ^ (n - k)) * P ^ k`
- `GppPringsheim.summable_of_ofReal_ne_top` (proved): `theorem summable_of_ofReal_ne_top {f : ℕ → ℝ} (hf : ∀ n, 0 ≤ f n) (h : ∑' n, ENNReal.ofReal (f n) ≠ ⊤) : Summable f`
- `GppPringsheim.pringsheim` (proved): `theorem pringsheim (ha : ∀ n, 0 ≤ a n) {R : ℝ} (hR : 0 < R) (hconv : ∀ r, 0 ≤ r → r < R → Summable (fun n => a n * r ^ n)) {g : ℂ → ℂ} (hgR : AnalyticAt ℂ g (R : ℂ)) (hgh : ∀ z : ℂ, ‖z‖ < R → g z = h a z) : ∃ r, R < r ∧ Summable (fun n => a n * r ^ n)`

Declarations in module at pin: 7 (5 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
