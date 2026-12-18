# SewingFormSpec

*Module `GppVerify/RiemannHypothesis/SewingFormSpec.lean`, namespace `GppSewingFormSpec`.*

**Provenance:** `definition-construction` (Q_spec specification, two faces, truncation consistency) + `gpp-native-novel` (coefficient identification under adjoined levels) + `conjecture-open` (deriving the three adjoined items).

**Aliases / search terms:** Q_spec, sewing form, three adjoined levels, GlobalCompat, ArchTrivial


## Purpose

This module states the target form of the e_corr sewing problem exactly and checks it in the kernel.

## Place in the whole

This module presents the sewing form Q_spec as a concrete object, together with its two faces and the three adjoined levels.

## Main results

- `GppSewingFormSpec.autocorr_neg_eq` — `theorem autocorr_neg_eq {f : ℝ → ℝ} (hf : IsTestFunction f) (v : ℝ) : autocorr f (-v) = autocorr f v`
- `GppSewingFormSpec.integral_wN` — `theorem integral_wN {f : ℝ → ℝ} (hf : IsTestFunction f) (N : ℕ) : ∫ r : ℝ, wN N r * ‖hline f r‖ ^ 2 = (∫ r : ℝ, rhoBar r * ‖hline f r‖ ^ 2) - ∑ n ∈ Finset.range (N + 1), 2 * pc n * ∫ r : ℝ, ‖hline f r‖ ^ 2 * Real.cos (r * Real.log n)`
- `GppSewingFormSpec.Qspec_eq_Qlag` — `theorem Qspec_eq_Qlag {f : ℝ → ℝ} (hf : IsTestFunction f) (N : ℕ) : Qspec N f = Qlag N f`
- `GppSewingFormSpec.Qspec_consistent` — `theorem Qspec_consistent {L : ℝ} (f : WindowCoreAt L) {N N' : ℕ} (hN : L < Real.log (N + 1)) (hNN : N ≤ N') : Qspec N' f.1 = Qspec N f.1`
- `GppSewingFormSpec.wN_even` — `theorem wN_even (N : ℕ) (r : ℝ) : wN N (-r) = wN N r`
- `GppSewingFormSpec.wN_continuous` — `theorem wN_continuous (N : ℕ) : Continuous (wN N)`
- `GppSewingFormSpec.wN_polyBdd` — `theorem wN_polyBdd (N : ℕ) : PolyBdd (wN N)`
- `GppSewingFormSpec.isTestFunction_U` — `theorem isTestFunction_U {f : ℝ → ℝ} (hf : IsTestFunction f) (a : ℝ) : IsTestFunction (U a f)`
- `GppSewingFormSpec.spectralTransform_U` — `theorem spectralTransform_U (g : ℝ → ℝ) (a : ℝ) (s : ℂ) : spectralTransform (U a g) s = Complex.exp ((s - 1 / 2) * (a : ℂ)) * spectralTransform g s`
- `GppSewingFormSpec.poleKilled_U` — `theorem poleKilled_U {f : ℝ → ℝ} (hk : PoleKilled f) (a : ℝ) : PoleKilled (U a f)`
- `GppSewingFormSpec.hline_U` — `theorem hline_U (g : ℝ → ℝ) (a r : ℝ) : hline (U a g) r = Complex.exp (Complex.I * ((r * a : ℝ) : ℂ)) * hline g r`
- `GppSewingFormSpec.U_support` — `theorem U_support {f : ℝ → ℝ} {L : ℝ} (hs : ∀ y : ℝ, L / 2 < |y| → f y = 0) (a : ℝ) : ∀ y : ℝ, L / 2 + |a| < |y| → U a f y = 0`
- `GppSewingFormSpec.coeff_prefactor_pos` — `theorem coeff_prefactor_pos {p : ℕ} (hp : p.Prime) (k : ℕ) : 0 < Real.log p * (p : ℝ) ^ (-(k : ℝ) / 2)`
- `GppSewingFormSpec.real_theta_excluded` — `theorem real_theta_excluded {α : ℕ → ℂ} (hU : LocalUnitary α) {p : ℕ} (hp : p.Prime) {θ : ℝ} (h : localCoeff (α p) p 1 = thetaCoeff θ p 1) : θ = 0`
- …and 4 further theorems in the module.


## Citations

- Daniel Toupin (2026), *s = Δ: The Riemann CFT*. Its relation to this article is sewing specification. Unpublished GPP preprint (v12 at 2026-12-16 record); arXiv/DOI unknown — audit flag.
- John Tate (1950), *Fourier Analysis in Number Fields and Hecke's Zeta Functions*. Its relation to this article is Tate functionals, level 1.

## Reading path

[s = Δ](../concepts/s-equals-delta.md) · [e_corr sewing identity](../concepts/e-corr-sewing-identity.md) · [COVERAGE](../COVERAGE.md)

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (fetched via GitHub API, 2026-12-18). Lean names verified against that tree.*
