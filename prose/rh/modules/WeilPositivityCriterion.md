# WeilPositivityCriterion

*Module `GppVerify/RiemannHypothesis/WeilPositivityCriterion.lean`, namespace `GppWeilCriterion`.*

**Provenance:** `gpp-formalization-known` — Weil/Bombieri criterion in Yakaboylu's finite paired form, formalized by GPP; not a GPP-native criterion.

**Aliases / search terms:** Weil criterion, paired form positivity, Bombieri refinement, Yakaboylu


## Purpose

This module assembles the rigorous finitely-supported content of Yakaboylu Theorem 5.1 and Proposition 5.3 (arXiv:2408.15135v14; equivalently Theorems 4.1–4.2 of the Abel-Cesàro companion paper `rh_cesaro_v2.tex`, and the operator-theoretic face of Bombieri's refinement of Weil's positivity criterion) as one theorem chain with no analytic input left implicit.

## Place in the whole

This module gives the finite Weil criterion, in which paired-form positivity on all finite zero subsets holds if and only if the zeros are on the line.

## Main results

- `GppWeilCriterion.involution_fixed_of_pairedForm_nonneg` — `theorem involution_fixed_of_pairedForm_nonneg {Z : Set ℂ} {ι : ℂ → ℂ} (hinv : ∀ ρ ∈ Z, ι (ι ρ) = ρ) (hcl : ∀ ρ ∈ Z, ι ρ ∈ Z) (hpos : ∀ S : Finset ℂ, ↑S ⊆ Z → ∀ c : ℂ → ℂ, 0 ≤ (pairedForm ι S c).re) {ρ₀ : ℂ} (hρ₀ : ρ₀ ∈ Z) : ι ρ₀ = ρ₀`
- `GppWeilCriterion.zetaInvolution_involutive` — `theorem zetaInvolution_involutive (ρ : ℂ) : zetaInvolution (zetaInvolution ρ) = ρ`
- `GppWeilCriterion.zetaInvolution_fixed_iff` — `theorem zetaInvolution_fixed_iff (ρ : ℂ) : zetaInvolution ρ = ρ ↔ ρ.re = 1 / 2`
- `GppWeilCriterion.nontrivialZeros_mem_involution` — `theorem nontrivialZeros_mem_involution {ρ : ℂ} (hρ : ρ ∈ nontrivialZeros) : zetaInvolution ρ ∈ nontrivialZeros`
- `GppWeilCriterion.rh_iff_weil_pairedForm_nonneg` — `theorem rh_iff_weil_pairedForm_nonneg : (∀ ρ ∈ nontrivialZeros, ρ.re = 1 / 2) ↔ (∀ S : Finset ℂ, ↑S ⊆ nontrivialZeros → ∀ c : ℂ → ℂ, 0 ≤ (pairedForm zetaInvolution S c).re)`
- `GppWeilCriterion.rh_of_weil_pairedForm_nonneg` — `theorem rh_of_weil_pairedForm_nonneg (hpos : ∀ S : Finset ℂ, ↑S ⊆ nontrivialZeros → ∀ c : ℂ → ℂ, 0 ≤ (pairedForm zetaInvolution S c).re) {ρ : ℂ} (hzero : riemannZeta ρ = 0) (h0 : 0 < ρ.re) (h1 : ρ.re < 1) : ρ.re = 1 / 2`


## Citations

- André Weil (1952), *Sur les 'formules explicites' de la théorie des nombres premiers*. Its relation to this article is original criterion.
- E. Bombieri (2000), *Remarks on Weil's Quadratic Functional in the Theory of Prime Numbers, I* — https://www.bdim.eu/item?id=RLIN_2000_9_11_3_183_0. Its relation to this article is refinement named in module. Module record names Bombieri's refinement of Weil's criterion.
- Enderalp Yakaboylu (year unknown), *Nontrivial Riemann Zeros as Spectrum* — arXiv:2408.15135. Its relation to this article is theorem 5.1 + Proposition 5.3 as cited in module. Module cites Theorem 5.1 + Proposition 5.3, arXiv:2408.15135v14 (blueprint also cites v15); year unknown in record — audit flag.

## Reading path

[s = Δ](../concepts/s-equals-delta.md) · [e_corr sewing identity](../concepts/e-corr-sewing-identity.md) · [COVERAGE](../COVERAGE.md)

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (fetched via GitHub API, 2026-12-18). Lean names verified against that tree.*
