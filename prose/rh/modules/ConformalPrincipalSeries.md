# ConformalPrincipalSeries

*Module `GppVerify/RiemannHypothesis/ConformalPrincipalSeries.lean`, namespace `GppConformalGroup`.*

**Provenance:** `gpp-formalization-known` — classical SL(2,ℝ) weight-Δ action and principal-series unitarity, GPP formalization.

**Aliases / search terms:** conformal group action, Weyl inversion, dilation isometry, principal series


## Purpose

The one-dimensional conformal group `SL(2, ℝ)` acts on functions on the line through the weight-`Δ` representation `(π_Δ(g) f)(x) = |cx + d|^{-2Δ} f((ax + b)/(cx + d))`.  This module defines the three generating families on `ℝ → ℂ` and proves the group relations that make them an action of `PSL(2, ℝ)`.

## Place in the whole

This module gives the weight-Δ conformal group action, which is an isometry exactly on the principal series.

## Main results

- `GppConformalGroup.cocycle_mul` — `theorem cocycle_mul (Δ : ℂ) (y z : ℝ) : cocycle Δ (y * z) = cocycle Δ y * cocycle Δ z`
- `GppConformalGroup.cocycle_inv` — `theorem cocycle_inv (Δ : ℂ) {y : ℝ} (hy : y ≠ 0) : cocycle Δ y⁻¹ * cocycle Δ y = 1`
- `GppConformalGroup.cocycle_ne_zero` — `theorem cocycle_ne_zero (Δ : ℂ) {y : ℝ} (hy : y ≠ 0) : cocycle Δ y ≠ 0`
- `GppConformalGroup.cocycle_neg` — `theorem cocycle_neg (Δ : ℂ) (y : ℝ) : cocycle Δ (-y) = cocycle Δ y`
- `GppConformalGroup.weyl_weyl` — `theorem weyl_weyl (Δ : ℂ) (f : ℝ → ℂ) {x : ℝ} (hx : x ≠ 0) : weyl Δ (weyl Δ f) x = f x`
- `GppConformalGroup.inv_cpow_real` — `theorem inv_cpow_real (Δ : ℂ) {a : ℝ} (ha : 0 < a) : ((a⁻¹ : ℝ) : ℂ) ^ Δ = (((a : ℝ) : ℂ) ^ Δ)⁻¹`
- `GppConformalGroup.cocycle_pos` — `theorem cocycle_pos (Δ : ℂ) {a : ℝ} (ha : 0 < a) : cocycle Δ a = ((a : ℝ) : ℂ) ^ (-2 * Δ)`
- `GppConformalGroup.weyl_dil_weyl` — `theorem weyl_dil_weyl (Δ : ℂ) (f : ℝ → ℂ) {a x : ℝ} (ha : 0 < a) (hx : x ≠ 0) : weyl Δ (dilΔ Δ a (weyl Δ f)) x = dilΔ Δ a⁻¹ f x`
- `GppConformalGroup.dil_trans` — `theorem dil_trans (Δ : ℂ) (f : ℝ → ℂ) {a : ℝ} (ha : a ≠ 0) (b x : ℝ) : dilΔ Δ a (trans b f) x = trans (b / a) (dilΔ Δ a f) x`
- `GppConformalGroup.weyl_trans_weyl` — `theorem weyl_trans_weyl (Δ : ℂ) (f : ℝ → ℂ) {b x : ℝ} (hx : x ≠ 0) (hbx : b * x ≠ 1) : weyl Δ (trans b (weyl Δ f)) x = cocycle Δ (1 - b * x) * f (x / (1 - b * x))`
- `GppConformalGroup.modular_relation` — `theorem modular_relation (Δ : ℂ) (f : ℝ → ℂ) {x : ℝ} (hx0 : x ≠ 0) (hx1 : x + 1 ≠ 0) : trans 1 (weyl Δ (trans 1 (weyl Δ (trans 1 (weyl Δ f))))) x = f x`
- `GppConformalGroup.norm_cocycle_half` — `theorem norm_cocycle_half {Δ : ℂ} (h : Δ.re = 1 / 2) {y : ℝ} (hy : y ≠ 0) : ‖cocycle Δ y‖ = |y|⁻¹`
- `GppConformalGroup.trans_isometry` — `theorem trans_isometry (b : ℝ) (f : ℝ → ℂ) : ∫ x, ‖trans b f x‖ ^ 2 = ∫ x, ‖f x‖ ^ 2`
- `GppConformalGroup.dil_isometry` — `theorem dil_isometry {Δ : ℂ} (h : Δ.re = 1 / 2) (f : ℝ → ℂ) {a : ℝ} (ha : 0 < a) : ∫ x, ‖dilΔ Δ a f x‖ ^ 2 = ∫ x, ‖f x‖ ^ 2`
- …and 2 further theorems in the module.


## Citations

- Sabrina Pasterski, Shu-Heng Shao (2017), *A Conformal Basis for Flat Space Amplitudes* — arXiv:1705.01027 — doi:10.1103/PhysRevD.96.065022 — https://arxiv.org/abs/1705.01027. Its relation to this article is principal-series unitarity context. Cited in GPPVerify blueprint (principal series Δ=d/2+iν, §4.2, eqs. (4.7)–(4.9)).

## Reading path

[s = Δ](../concepts/s-equals-delta.md) · [e_corr sewing identity](../concepts/e-corr-sewing-identity.md) · [COVERAGE](../COVERAGE.md)

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (fetched via GitHub API, 2026-12-18). Lean names verified against that tree.*
