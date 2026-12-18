# GammaWienerHopfFactor

*Module `GppVerify/QuantumGravity/GammaWienerHopfFactor.lean` · topic QuantumGravity · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Proves the real-axis factorization H₊(k)H₋(k)=sech(k/2)² for normalized half-Gamma factors and its integer-power semigroup. Half-plane holomorphy and outer-function theory are explicitly not claimed.

## Why it matters

It gives an exact factor pair whose product is the sech-squared spectral weight.

## Provenance

- Label: `gpp-formalization-known`
- Note: Real-axis identity proved from a half-shift reflection identity; full Wiener–Hopf theory is classical and not formalized here.
- Authors: unknown (audit pending)

## Citations

- Wiener–Hopf factorization (primary citation unknown from source)

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppGammaWienerHopf.Hminus_eq_conj_Hplus` (proved): `theorem Hminus_eq_conj_Hplus (k : ℝ) : Hminus k = conj (Hplus k)`
- `GppGammaWienerHopf.norm_Hminus_eq_norm_Hplus` (proved): `theorem norm_Hminus_eq_norm_Hplus (k : ℝ) : ‖Hminus k‖ = ‖Hplus k‖`
- `GppGammaWienerHopf.Hplus_mul_Hminus` (proved): `theorem Hplus_mul_Hminus (k : ℝ) : Hplus k * Hminus k = ((1 / (Real.cosh (k / 2)) ^ 2 : ℝ) : ℂ)`
- `GppGammaWienerHopf.Hplus_ne_zero` (proved): `theorem Hplus_ne_zero (k : ℝ) : Hplus k ≠ 0`
- `GppGammaWienerHopf.Hminus_ne_zero` (proved): `theorem Hminus_ne_zero (k : ℝ) : Hminus k ≠ 0`
- `GppGammaWienerHopf.norm_Hminus_div_Hplus` (proved): `theorem norm_Hminus_div_Hplus (k : ℝ) : ‖Hminus k / Hplus k‖ = 1`
- `GppGammaWienerHopf.norm_Hminus_div_Hplus_pow` (proved): `theorem norm_Hminus_div_Hplus_pow (m : ℕ) (k : ℝ) : ‖(Hminus k / Hplus k) ^ m‖ = 1`
- `GppGammaWienerHopf.Hplus_pow_mul_Hminus_pow` (proved): `theorem Hplus_pow_mul_Hminus_pow (m : ℕ) (k : ℝ) : Hplus k ^ m * Hminus k ^ m = (((1 / (Real.cosh (k / 2)) ^ 2 : ℝ) : ℂ) ^ m)`

Declarations in module at pin: 10 (8 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
