# WeierstrassProduct

*Module `GppVerify/Upstream/WeierstrassProduct.lean` · topic Upstream · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Proves the constructive half of Weierstrass factorization: under Σ‖a_n‖^{−(p+1)}<∞, the product ∏'E_p(z/a_n) converges locally uniformly, is entire, and vanishes exactly at the prescribed points.

## Why it matters

Entire functions with prescribed zeros are the Hadamard-product building block.

## Provenance

- Label: `classical-transcribed`
- Note: Classical Weierstrass product, formalized from Mathlib's factor estimate.
- Authors: unknown (audit pending)

## Citations

- Weierstrass, K. (year/title unknown from source), Weierstrass products

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `Complex.weierstrassProduct_zero` (proved): `theorem weierstrassProduct_zero (p : ℕ) (a : ℕ → ℂ) : weierstrassProduct p a 0 = 1`
- `Complex.eventually_lt_norm` (proved): `theorem eventually_lt_norm (ha : ∀ n, a n ≠ 0) (hs : Summable fun n => ‖a n‖⁻¹ ^ (p + 1)) {R : ℝ} (hR : 0 < R) : ∀ᶠ n in atTop, R < ‖a n‖`
- `Complex.hasProdLocallyUniformlyOn_weierstrassProduct` (proved): `theorem hasProdLocallyUniformlyOn_weierstrassProduct (ha : ∀ n, a n ≠ 0) (hs : Summable fun n => ‖a n‖⁻¹ ^ (p + 1)) {R : ℝ} (hR : 0 < R) : HasProdLocallyUniformlyOn (fun n z => weierstrassFactor p (z / a n)) (weierstrassProduct p a) (ball (0 : ℂ) R)`
- `Complex.differentiable_weierstrassProduct` (proved): `theorem differentiable_weierstrassProduct (ha : ∀ n, a n ≠ 0) (hs : Summable fun n => ‖a n‖⁻¹ ^ (p + 1)) : Differentiable ℂ (weierstrassProduct p a)`
- `hasProd_zero_of_eq_zero` (proved): `theorem _root_.hasProd_zero_of_eq_zero {ι M : Type*} [CommMonoidWithZero M] [TopologicalSpace M] {f : ι → M} {i₀ : ι} (h : f i₀ = 0) : HasProd f 0`
- `Complex.summable_norm_weierstrassFactor_sub_one` (proved): `theorem summable_norm_weierstrassFactor_sub_one (ha : ∀ n, a n ≠ 0) (hs : Summable fun n => ‖a n‖⁻¹ ^ (p + 1)) (z : ℂ) : Summable fun n => ‖weierstrassFactor p (z / a n) - 1‖`
- `Complex.weierstrassProduct_eq_zero_iff` (proved): `theorem weierstrassProduct_eq_zero_iff (ha : ∀ n, a n ≠ 0) (hs : Summable fun n => ‖a n‖⁻¹ ^ (p + 1)) {z : ℂ} : weierstrassProduct p a z = 0 ↔ ∃ n, a n = z`

Declarations in module at pin: 8 (7 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
