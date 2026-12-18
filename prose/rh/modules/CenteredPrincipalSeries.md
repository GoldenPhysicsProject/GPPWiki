# CenteredPrincipalSeries

*Module `GppVerify/RiemannHypothesis/CenteredPrincipalSeries.lean`, namespace `GppCenteredPS`.*

**Provenance:** `gpp-formalization-known` — classical Casimir, centred formulation from Codex's GPP-bridge notes (novelty audit flag).

**Aliases / search terms:** centered principal series, Casimir detector, C_ps


## Purpose

The source of this module is Codex, in GPP-bridge `research/codex/` (commits `9de8fa5`, `9dcd4d5`, `bd1c7cc`), and the source notes are *`2026-10-02_celestial_casimir_bulk_bridge.md`, §§1–2; *`2026-10-03_universal_centered_principal_series.md`; and *`2026-10-03_wall_krylov_shell_test.md`, §5.

## Place in the whole

This module gives the principal-series Casimir for any self-dual L-function, and the line is detected by C_ps being real and at least 1.

## Main results

- `GppCenteredPS.reflect_iff` — `theorem reflect_iff (c s : ℂ) : delta c (2 * c - s) = 2 - delta c s`
- `GppCenteredPS.re_delta_eq_one_iff` — `theorem re_delta_eq_one_iff (c : ℝ) (s : ℂ) : (delta c s).re = 1 ↔ s.re = c`
- `GppCenteredPS.psCasimir_eq` — `theorem psCasimir_eq (c s : ℂ) : psCasimir c s = 1 - (s - c) ^ 2`
- `GppCenteredPS.psCasimir_line` — `theorem psCasimir_line (c γ : ℝ) : psCasimir c (c + γ * Complex.I) = 1 + γ ^ 2`
- `GppCenteredPS.psCasimir_ge_one_iff` — `theorem psCasimir_ge_one_iff (c : ℝ) (s : ℂ) : ((psCasimir c s).im = 0 ∧ 1 ≤ (psCasimir c s).re) ↔ s.re = c`
- `GppCenteredPS.psCasimir_half` — `theorem psCasimir_half (s : ℂ) : psCasimir (1 / 2) s = GppCasimirCriticalLine.casimir s + 3 / 4`
- `GppCenteredPS.quartet_even` — `theorem quartet_even (δ γ : ℝ) (z : ℂ) : quartet δ γ (-z) = quartet δ γ z`
- `GppCenteredPS.quartet_conj` — `theorem quartet_conj (δ γ : ℝ) (z : ℂ) : quartet δ γ ((starRingEnd ℂ) z) = (starRingEnd ℂ) (quartet δ γ z)`
- `GppCenteredPS.quartet_zero` — `theorem quartet_zero (δ γ : ℝ) : quartet δ γ 0 = (((δ : ℂ) ^ 2 + (γ : ℂ) ^ 2)) ^ 2`
- `GppCenteredPS.quartet_zero_pos` — `theorem quartet_zero_pos (δ γ : ℝ) (h : γ ≠ 0) : 0 < (δ ^ 2 + γ ^ 2) ^ 2`
- `GppCenteredPS.quartet_vanishes` — `theorem quartet_vanishes (δ γ : ℝ) (σ τ : ℝ) (hσ : σ = 1 ∨ σ = -1) (hτ : τ = 1 ∨ τ = -1) : quartet δ γ (σ * δ + τ * γ * Complex.I) = 0`


## Citations

- Codex (GPP seat) (2026), *2026-10-02_celestial_casimir_bulk_bridge.md §§1–2; 2026-10-03_universal_centered_principal_series.md; 2026-10-03_wall_krylov_shell_test.md §5 (GPP-bridge research/codex/)*. Its relation to this article is source notes.
- Sabrina Pasterski, Shu-Heng Shao (2017), *A Conformal Basis for Flat Space Amplitudes* — arXiv:1705.01027 — doi:10.1103/PhysRevD.96.065022 — https://arxiv.org/abs/1705.01027. Its relation to this article is principal-series context. Cited in GPPVerify blueprint (principal series Δ=d/2+iν, §4.2, eqs. (4.7)–(4.9)).

## Reading path

[s = Δ](../concepts/s-equals-delta.md) · [e_corr sewing identity](../concepts/e-corr-sewing-identity.md) · [COVERAGE](../COVERAGE.md)

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (fetched via GitHub API, 2026-12-18). Lean names verified against that tree.*
