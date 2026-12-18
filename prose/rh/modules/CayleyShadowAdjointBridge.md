# CayleyShadowAdjointBridge

*Module `GppVerify/RiemannHypothesis/CayleyShadowAdjointBridge.lean`, namespace `GppCayleyShadowAdjointBridge`.*

**Provenance:** `definition-construction` — elementary β-chart algebra; shadow = adjoint reading is GPP framing (novelty audit flag).

**Aliases / search terms:** β coordinate, shadow is inversion, adjoint iff critical line


## Purpose

This module puts the shadow involution and the adjoint in the β coordinate and proves that they agree exactly on the critical line.

## Place in the whole

This module gives the β coordinate, in which the shadow is inversion and the adjoint is conjugation, and their agreement is the critical line.

## Main results

- `GppCayleyShadowAdjointBridge.beta_injective_of_ne_zero` — `theorem beta_injective_of_ne_zero {s t : ℂ} (hs : s ≠ 0) (ht : t ≠ 0) (h : beta s = beta t) : s = t`
- `GppCayleyShadowAdjointBridge.beta_conj` — `theorem beta_conj (s : ℂ) : beta ((starRingEnd ℂ) s) = (starRingEnd ℂ) (beta s)`
- `GppCayleyShadowAdjointBridge.beta_shadow_eq_inv` — `theorem beta_shadow_eq_inv (s : ℂ) (_hs0 : s ≠ 0) (hs1 : s ≠ 1) : beta (1 - s) = (beta s)⁻¹`
- `GppCayleyShadowAdjointBridge.norm_one_of_inv_eq_conj` — `theorem norm_one_of_inv_eq_conj (z : ℂ) (hz : z ≠ 0) (h : z⁻¹ = (starRingEnd ℂ) z) : ‖z‖ = 1`
- `GppCayleyShadowAdjointBridge.conj_eq_shadow_of_critical` — `theorem conj_eq_shadow_of_critical (s : ℂ) (hs : s.re = (1 / 2 : ℝ)) : (starRingEnd ℂ) s = 1 - s`
- `GppCayleyShadowAdjointBridge.beta_shadow_eq_adjoint_iff_critical` — `theorem beta_shadow_eq_adjoint_iff_critical (s : ℂ) (hs0 : s ≠ 0) (hs1 : s ≠ 1) : beta (1 - s) = (starRingEnd ℂ) (beta s) ↔ s.re = (1 / 2 : ℝ)`
- `GppCayleyShadowAdjointBridge.beta_inv_eq_conj_of_critical` — `theorem beta_inv_eq_conj_of_critical (s : ℂ) (hs0 : s ≠ 0) (hs1 : s ≠ 1) (hcrit : s.re = (1 / 2 : ℝ)) : (beta s)⁻¹ = (starRingEnd ℂ) (beta s)`
- `GppCayleyShadowAdjointBridge.beta_norm_one_of_critical` — `theorem beta_norm_one_of_critical (s : ℂ) (hs0 : s ≠ 0) (hs1 : s ≠ 1) (hcrit : s.re = (1 / 2 : ℝ)) : ‖beta s‖ = 1`


## Citations

- Daniel Toupin (2026), *s = Δ: The Riemann CFT*. Its relation to this article is disk/unitarity framing. Unpublished GPP preprint (v12 at 2026-12-16 record); arXiv/DOI unknown — audit flag.

## Reading path

[s = Δ](../concepts/s-equals-delta.md) · [e_corr sewing identity](../concepts/e-corr-sewing-identity.md) · [COVERAGE](../COVERAGE.md)

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (fetched via GitHub API, 2026-12-18). Lean names verified against that tree.*
