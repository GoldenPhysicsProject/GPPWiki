# ConstantWeightObstruction

*Module `GppVerify/RiemannHypothesis/ConstantWeightObstruction.lean`, namespace `GppConstantWeightObstruction`.*

**Provenance:** `falsifier-nogo` + `numerical-evidence` (ratio values 1.976 / 1.283 / 0.877 in the module record).

**Aliases / search terms:** ratio separation, constant weight obstruction, numeric ratios


## Purpose

The constant-weight conjecture for `e_corr` on the pole-killed window core is **false**. Numeric evaluation on explicit pole-killed window functions, which use an even bump basis `cos²(πy/L)` with the first harmonic adjusted to kill both exponential moments, gives the following values for the ratio of the `ρ̄`-weighted integral to the unweighted integral: `L = 0.2` gives `1.976`, `L = 0.4` gives `1.283`, `L = 0.6` gives `0.877`. The ratio intervals are disjoint at any reasonable error width, and the ratio moves with the test function.

## Place in the whole

This module gives the abstract ratio-separation lemma behind the constant-weight refutation, together with the numeric regression record.

## Main results

- `GppConstantWeightObstruction.no_constant_weight_of_ratio_separation` — `theorem no_constant_weight_of_ratio_separation (f g : WindowCore) (hsep : weightedProfile g * unweightedProfile f ≠ weightedProfile f * unweightedProfile g) : ¬ ∃ κ : ℝ, ECorrWindow κ`


## Citations

- Daniel Toupin (2026), *s = Δ: The Riemann CFT*. Its relation to this article is e_corr programme. Unpublished GPP preprint (v12 at 2026-12-16 record); arXiv/DOI unknown — audit flag.

## Reading path

[s = Δ](../concepts/s-equals-delta.md) · [e_corr sewing identity](../concepts/e-corr-sewing-identity.md) · [COVERAGE](../COVERAGE.md)

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (fetched via GitHub API, 2026-12-18). Lean names verified against that tree.*
