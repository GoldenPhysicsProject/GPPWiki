# ECorrPaleyWienerFalsifier

*Module `GppVerify/RiemannHypothesis/ECorrPaleyWienerFalsifier.lean`, namespace `GppECorrPaleyWienerFalsifier`.*

**Provenance:** `falsifier-nogo` — analyticity/strip-growth selector falsified at every exponent (witness cos r).

**Aliases / search terms:** Paley–Wiener falsifier, cos r annihilator


## Purpose

`ECorrSelectorGrowth` named the open proposition `PaleyWienerAnnihilatorExists`: a nonzero even perturbation with an entire extension of polynomial growth in the strip `|Im z| ≤ 1/2` that annihilates every core profile. This module proves it, with the witness `Real.cos`.

## Place in the whole

The Paley–Wiener falsifier is true: cos r kills the analyticity selector at every exponent.

## Main results

- `GppECorrPaleyWienerFalsifier.norm_cos_strip_le` — `theorem norm_cos_strip_le {z : ℂ} (hz : |z.im| ≤ 1 / 2) : ‖Complex.cos z‖ ≤ Real.exp (1 / 2)`
- `GppECorrPaleyWienerFalsifier.selectorData_cos` — `theorem selectorData_cos : SelectorData Real.cos 0`
- `GppECorrPaleyWienerFalsifier.cos_annihilator_one` — `theorem cos_annihilator_one : Annihilator Real.cos`
- `GppECorrPaleyWienerFalsifier.integrable_cos_profile` — `theorem integrable_cos_profile (f : WindowCore) : Integrable (fun r : ℝ => Real.cos r * ‖hline f.1 r‖ ^ 2)`
- `GppECorrPaleyWienerFalsifier.paleyWienerAnnihilatorExists` — `theorem paleyWienerAnnihilatorExists : PaleyWienerAnnihilatorExists`
- `GppECorrPaleyWienerFalsifier.selector_intersection_nontrivial` — `theorem selector_intersection_nontrivial (n : ℕ) : ¬ ∀ u : ℝ → ℝ, SelectorData u n → Annihilator u → (∀ f : WindowCore, Integrable (fun r : ℝ => u r * ‖hline f.1 r‖ ^ 2)) → ∀ r : ℝ, u r = 0`


## Citations

- Daniel Toupin (2026), *s = Δ: The Riemann CFT*. Its relation to this article is selector no-gos. Unpublished GPP preprint (v12 at 2026-12-16 record); arXiv/DOI unknown — audit flag.

## Reading path

[s = Δ](../concepts/s-equals-delta.md) · [e_corr sewing identity](../concepts/e-corr-sewing-identity.md) · [COVERAGE](../COVERAGE.md)

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (fetched via GitHub API, 2026-12-18). Lean names verified against that tree.*
