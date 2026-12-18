# ConformalShadow

*Module `GppVerify/RiemannHypothesis/ConformalShadow.lean`, namespace `GppConformalShadow`.*

**Provenance:** `gpp-formalization-known` — classical 1D celestial shadow kinematics, GPP formalization.

**Aliases / search terms:** shadow inversion J, Mellin shadow, dilation, L²((0,∞))


## Purpose

This module gives the kinematics of the one-dimensional celestial conformal quantum mechanics on `L²((0,∞), dx)`.

## Place in the whole

This module gives the kinematics of the one-dimensional celestial theory: dilation, shadow inversion, and the Mellin picture.

## Main results

- `GppConformalShadow.shadow_shadow` — `theorem shadow_shadow (f : ℝ → ℂ) {x : ℝ} (hx : x ≠ 0) : shadow (shadow f) x = f x`
- `GppConformalShadow.shadow_dil` — `theorem shadow_dil (f : ℝ → ℂ) {a x : ℝ} (ha : 0 < a) (hx : x ≠ 0) : shadow (dil a (shadow f)) x = dil a⁻¹ f x`
- `GppConformalShadow.integral_norm_sq_shadow` — `theorem integral_norm_sq_shadow (f : ℝ → ℂ) : ∫ x in Ioi (0 : ℝ), ‖shadow f x‖ ^ 2 = ∫ x in Ioi (0 : ℝ), ‖f x‖ ^ 2`
- `GppConformalShadow.integral_norm_sq_dil` — `theorem integral_norm_sq_dil (f : ℝ → ℂ) {a : ℝ} (ha : 0 < a) : ∫ x in Ioi (0 : ℝ), ‖dil a f x‖ ^ 2 = ∫ x in Ioi (0 : ℝ), ‖f x‖ ^ 2`
- `GppConformalShadow.mellin_shadow` — `theorem mellin_shadow (f : ℝ → ℂ) (s : ℂ) : mellin (shadow f) s = mellin f (1 - s)`
- `GppConformalShadow.dil_cpow` — `theorem dil_cpow (ρ : ℂ) {a x : ℝ} (ha : 0 < a) (hx : 0 < x) : dil a (fun y : ℝ => (y : ℂ) ^ (ρ - 1)) x = (a : ℂ) ^ (ρ - 1 / 2) * (x : ℂ) ^ (ρ - 1)`
- `GppConformalShadow.shadow_cpow` — `theorem shadow_cpow (ρ : ℂ) {x : ℝ} (hx : 0 < x) : shadow (fun y : ℝ => (y : ℂ) ^ (ρ - 1)) x = (x : ℂ) ^ ((1 - ρ) - 1)`
- `GppConformalShadow.shadow_eq_zero_of_lt_one` — `theorem shadow_eq_zero_of_lt_one {f : ℝ → ℂ} (hf : ∀ y, 1 < y → f y = 0) {x : ℝ} (hx0 : 0 < x) (hx1 : x < 1) : shadow f x = 0`
- `GppConformalShadow.integral_norm_sq_shadow_Ioi` — `theorem integral_norm_sq_shadow_Ioi {f : ℝ → ℂ} (hf : ∀ y, 1 < y → f y = 0) (hint : IntegrableOn (fun x => ‖shadow f x‖ ^ 2) (Ioi (0 : ℝ))) : ∫ x in Ioi (1 : ℝ), ‖shadow f x‖ ^ 2 = ∫ x in Ioi (0 : ℝ), ‖f x‖ ^ 2`
- `GppConformalShadow.mellin_shadow_gaussian` — `theorem mellin_shadow_gaussian {s : ℂ} (h0 : 0 < s.re) (h1 : s.re < 1) : mellin (shadow fun x : ℝ => (Real.exp (-Real.pi * x ^ 2) : ℂ)) s = GppArchimedeanCelestial.shadowCoeff s * mellin (fun x : ℝ => (Real.exp (-Real.pi * x ^ 2) : ℂ)) s`
- `GppConformalShadow.shadow_arith_identity` — `theorem shadow_arith_identity {s : ℂ} (h0 : 0 < s.re) (h1 : s.re < 1) : (1 - s) * GppArchimedeanCelestial.shadowCoeff s * mellin (shadow GppNymanBeurling.fracInv) s = s * mellin GppNymanBeurling.fracInv s`


## Citations

- Sabrina Pasterski, Shu-Heng Shao (2017), *A Conformal Basis for Flat Space Amplitudes* — arXiv:1705.01027 — doi:10.1103/PhysRevD.96.065022 — https://arxiv.org/abs/1705.01027. Its relation to this article is celestial conformal basis context. Cited in GPPVerify blueprint (principal series Δ=d/2+iν, §4.2, eqs. (4.7)–(4.9)).

## Reading path

[s = Δ](../concepts/s-equals-delta.md) · [e_corr sewing identity](../concepts/e-corr-sewing-identity.md) · [COVERAGE](../COVERAGE.md)

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (fetched via GitHub API, 2026-12-18). Lean names verified against that tree.*
