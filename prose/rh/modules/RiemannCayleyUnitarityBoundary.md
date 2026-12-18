# RiemannCayleyUnitarityBoundary

*Module `GppVerify/RiemannHypothesis/RiemannCayleyUnitarityBoundary.lean`, namespace `GppRiemannCayleyUnitarityBoundary`.*

**Provenance:** `definition-construction` — elementary Cayley-chart facts and exact defect formulas.

**Aliases / search terms:** Cayley norm, unitary boundary, defect formula, contraction/expansion pair


## Purpose

This module uses the Cayley coordinate to present the critical line as the unitary boundary of the chart, with exact defect formulas.

## Place in the whole

This module presents the critical line as the unitary boundary of the Cayley chart, with exact defect formulas.

## Main results

- `GppRiemannCayleyUnitarityBoundary.cayley_lt_one_iff` — `theorem cayley_lt_one_iff (sigma t : ℝ) (hden : 0 < sigma^2 + t^2) : cayleyNormSq sigma t < 1 ↔ (1 / 2 : ℝ) < sigma`
- `GppRiemannCayleyUnitarityBoundary.cayley_eq_one_iff` — `theorem cayley_eq_one_iff (sigma t : ℝ) (hden : 0 < sigma^2 + t^2) : cayleyNormSq sigma t = 1 ↔ sigma = (1 / 2 : ℝ)`
- `GppRiemannCayleyUnitarityBoundary.one_lt_cayley_iff` — `theorem one_lt_cayley_iff (sigma t : ℝ) (hden : 0 < sigma^2 + t^2) : 1 < cayleyNormSq sigma t ↔ sigma < (1 / 2 : ℝ)`
- `GppRiemannCayleyUnitarityBoundary.cayley_norm_sq_sub_one` — `theorem cayley_norm_sq_sub_one (sigma t : ℝ) (hden : sigma^2 + t^2 ≠ 0) : cayleyNormSq sigma t - 1 = (1 - 2 * sigma) / (sigma^2 + t^2)`
- `GppRiemannCayleyUnitarityBoundary.cayley_right_shift_defect` — `theorem cayley_right_shift_defect (delta t : ℝ) (hden : 0 < ((1 / 2 : ℝ) + delta)^2 + t^2) : 1 - cayleyNormSq ((1 / 2 : ℝ) + delta) t = (2 * delta) / (((1 / 2 : ℝ) + delta)^2 + t^2)`
- `GppRiemannCayleyUnitarityBoundary.cayley_right_shift_defect_pos` — `theorem cayley_right_shift_defect_pos (delta t : ℝ) (hdelta : 0 < delta) (hden : 0 < ((1 / 2 : ℝ) + delta)^2 + t^2) : 0 < 1 - cayleyNormSq ((1 / 2 : ℝ) + delta) t`
- `GppRiemannCayleyUnitarityBoundary.reflected_cayley_norm_sq_reciprocal` — `theorem reflected_cayley_norm_sq_reciprocal (sigma t : ℝ) (_hden : 0 < sigma^2 + t^2) (_hnum : 0 < (sigma - 1)^2 + t^2) : cayleyNormSq (1 - sigma) t = 1 / cayleyNormSq sigma t`
- `GppRiemannCayleyUnitarityBoundary.reflected_right_half_becomes_expansive` — `theorem reflected_right_half_becomes_expansive (sigma t : ℝ) (_hden : 0 < sigma^2 + t^2) (hrefden : 0 < (1 - sigma)^2 + t^2) (hsigma : (1 / 2 : ℝ) < sigma) : 1 < cayleyNormSq (1 - sigma) t`


## Citations

- No external citation: elementary chart algebra; classical Cayley source not named in the module record — audit flag.

## Reading path

[s = Δ](../concepts/s-equals-delta.md) · [e_corr sewing identity](../concepts/e-corr-sewing-identity.md) · [COVERAGE](../COVERAGE.md)

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (fetched via GitHub API, 2026-12-18). Lean names verified against that tree.*
