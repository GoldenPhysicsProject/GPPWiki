# SewingAdjunctionIndependence

*Module `GppVerify/RiemannHypothesis/SewingAdjunctionIndependence.lean`, namespace `GppSewingAdjunctionIndependence`.*

**Provenance:** `falsifier-nogo` — GPP-native independence countermodels: no adjoined level follows from the level below.

**Aliases / search terms:** adjunction independence, flip at 2, level 1/2/3 independence


## Purpose

The sewing form `Qspec` on windows is specified in `SewingFormSpec`. Identifying its prime part with the Euler-factor coefficients of `ζ` takes three adjoined items on top of the shadow package.

## Place in the whole

This module gives the independence receipts, which show that none of the three adjoined items follows from the level below.

## Main results

- `GppSewingAdjunctionIndependence.unitary_not_both_zero` — `theorem unitary_not_both_zero {a : ℂ} (h : ‖a‖ = 1) : ¬ (a.re = 0 ∧ (a ^ 2).re = 0)`
- `GppSewingAdjunctionIndependence.localUnitary_prime_coeffs_not_both_zero` — `theorem localUnitary_prime_coeffs_not_both_zero {α : ℕ → ℂ} (hU : LocalUnitary α) {p : ℕ} (hp : p.Prime) : ¬ (localCoeff (α p) p 1 = 0 ∧ localCoeff (α p) p 2 = 0)`
- `GppSewingAdjunctionIndependence.flip_localUnitary` — `theorem flip_localUnitary : LocalUnitary flipChar`
- `GppSewingAdjunctionIndependence.exists_int_of_exp_eq_one` — `theorem exists_int_of_exp_eq_one {x : ℝ} (h : Complex.exp (Complex.I * (x : ℂ)) = 1) : ∃ n : ℤ, x = (n : ℝ) * (2 * Real.pi)`
- `GppSewingAdjunctionIndependence.nat_log_three_five` — `theorem nat_log_three_five {a b : ℕ} (h : (a : ℝ) * Real.log 5 = (b : ℝ) * Real.log 3) : a = 0 ∧ b = 0`
- `GppSewingAdjunctionIndependence.globalCompat_trivial_of_three_five` — `theorem globalCompat_trivial_of_three_five {α : ℕ → ℂ} {τ : ℝ} (h : GlobalCompat α τ) (h3 : α 3 = 1) (h5 : α 5 = 1) : τ = 0`
- `GppSewingAdjunctionIndependence.flip_not_globalCompat` — `theorem flip_not_globalCompat : ¬ ∃ τ : ℝ, GlobalCompat flipChar τ`
- `GppSewingAdjunctionIndependence.localUnitary_not_globalCompat` — `theorem localUnitary_not_globalCompat : ∃ α : ℕ → ℂ, LocalUnitary α ∧ ¬ ∃ τ : ℝ, GlobalCompat α τ`
- `GppSewingAdjunctionIndependence.mTau_globalCompat` — `theorem mTau_globalCompat : GlobalCompat mTau 1`
- `GppSewingAdjunctionIndependence.mTau_not_archTrivial` — `theorem mTau_not_archTrivial : ¬ ArchTrivial (1 : ℝ)`
- `GppSewingAdjunctionIndependence.globalCompat_not_archTrivial` — `theorem globalCompat_not_archTrivial : ∃ (α : ℕ → ℂ) (τ : ℝ), LocalUnitary α ∧ GlobalCompat α τ ∧ ¬ ArchTrivial τ`
- `GppSewingAdjunctionIndependence.mTau_coeff_ne_zeta` — `theorem mTau_coeff_ne_zeta : localCoeff (mTau 2) 2 1 ≠ thetaCoeff 0 2 1`
- `GppSewingAdjunctionIndependence.globalCompat_coeff_neg` — `theorem globalCompat_coeff_neg {α β : ℕ → ℂ} {τ : ℝ} (hα : GlobalCompat α τ) (hβ : GlobalCompat β (-τ)) {p : ℕ} (hp : p.Prime) (k : ℕ) : localCoeff (α p) p k = localCoeff (β p) p k`


## Citations

- Daniel Toupin (2026), *s = Δ: The Riemann CFT*. Its relation to this article is independence receipts. Unpublished GPP preprint (v12 at 2026-12-16 record); arXiv/DOI unknown — audit flag.

## Reading path

[s = Δ](../concepts/s-equals-delta.md) · [e_corr sewing identity](../concepts/e-corr-sewing-identity.md) · [COVERAGE](../COVERAGE.md)

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (fetched via GitHub API, 2026-12-18). Lean names verified against that tree.*
