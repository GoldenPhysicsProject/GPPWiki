# ECorrSelectorGrowth

*Module `GppVerify/RiemannHypothesis/ECorrSelectorGrowth.lean`, namespace `GppECorrSelectorGrowth`.*

**Provenance:** `falsifier-nogo` + `numerical-evidence` (two-packet values) + `conjecture-open` as named in this module (`PaleyWienerAnnihilatorExists`, proved in `ECorrPaleyWienerFalsifier`).

**Aliases / search terms:** selector growth, Paley–Wiener annihilator, two-packet discriminator


## Purpose

This module applies the cheapest falsifier first. Evenness plus an entire extension plus polynomial growth in the strip `|Im z| ≤ 1/2` does not by itself exclude an annihilator perturbation: a Paley–Wiener perturbation whose inverse Fourier transform is an even bump supported outside `[-2 log 2, 2 log 2]` is even, entire, rapidly decaying on the real line and polynomially bounded in every bounded strip, while core autocorrelations are supported inside the window. That existence statement is named here as the open proposition `PaleyWienerAnnihilatorExists`, taken as a named hypothesis where used. The candidate killer is therefore not strip growth but smaller exponential type, or extra values such as the two-packet discriminator.

## Place in the whole

This module gives the selector layer: the analyticity and growth hypotheses, conditional uniqueness, and the two-packet values.

## Main results

- `GppECorrSelectorGrowth.analyticGrowth_add` — `theorem analyticGrowth_add {W U : ℂ → ℂ} {n : ℕ} (hW : AnalyticGrowth W n) (hU : AnalyticGrowth U n) : AnalyticGrowth (fun z => W z + U z) n`
- `GppECorrSelectorGrowth.selectorData_add` — `theorem selectorData_add {w u : ℝ → ℝ} {n : ℕ} (hw : SelectorData w n) (hu : SelectorData u n) : SelectorData (fun r => w r + u r) n`
- `GppECorrSelectorGrowth.ecorrWeight_add_annihilator` — `theorem ecorrWeight_add_annihilator {w u : ℝ → ℝ} (hw : ECorrWeight w) (hu : Annihilator u) (hintw : ∀ f : WindowCore, Integrable (fun r : ℝ => w r * ‖hline f.1 r‖ ^ 2)) (hintu : ∀ f : WindowCore, Integrable (fun r : ℝ => u r * ‖hline f.1 r`
- `GppECorrSelectorGrowth.selectorData_add_annihilator` — `theorem selectorData_add_annihilator {w u : ℝ → ℝ} {n : ℕ} (hw : SelectorData w n) (hu : SelectorData u n) (hweight : ECorrWeight w) (hann : Annihilator u) (hintw : ∀ f : WindowCore, Integrable (fun r : ℝ => w r * ‖hline f.1 r‖ ^ 2)) (hintu`
- `GppECorrSelectorGrowth.selector_unique_of_trivial_intersection` — `theorem selector_unique_of_trivial_intersection {n : ℕ} (htriv : ∀ u : ℝ → ℝ, SelectorData u n → Annihilator u → (∀ f : WindowCore, Integrable (fun r : ℝ => u r * ‖hline f.1 r‖ ^ 2)) → ∀ r : ℝ, u r = 0) {w w' : ℝ → ℝ} (hw : SelectorData w n`
- `GppECorrSelectorGrowth.analyticGrowth_mono` — `theorem analyticGrowth_mono {W : ℂ → ℂ} {m n : ℕ} (hmn : m ≤ n) (hW : AnalyticGrowth W m) : AnalyticGrowth W n`
- `GppECorrSelectorGrowth.selectorData_mono` — `theorem selectorData_mono {w : ℝ → ℝ} {m n : ℕ} (hmn : m ≤ n) (hw : SelectorData w m) : SelectorData w n`
- `GppECorrSelectorGrowth.paleyWiener_gives_second_selector` — `theorem paleyWiener_gives_second_selector (hPW : PaleyWienerAnnihilatorExists) {w : ℝ → ℝ} {n : ℕ} (hw : SelectorData w n) (hweight : ECorrWeight w) (hintw : ∀ f : WindowCore, Integrable (fun r : ℝ => w r * ‖hline f.1 r‖ ^ 2)) : ∃ (w' : ℝ →`
- `GppECorrSelectorGrowth.twoPacket_sign_separation` — `theorem twoPacket_sign_separation : 0 < zetaPacketValue ∧ thetaPacketValue < 0 ∧ zetaPacketValue - thetaPacketValue = 5377378253 / 100000000000`
- `GppECorrSelectorGrowth.twoPacket_sign_stable` — `theorem twoPacket_sign_stable {a b : ℝ} (ha : |a - zetaPacketValue| < 1916762008 / 100000000000) (hb : |b - thetaPacketValue| < 1916762008 / 100000000000) : 0 < a ∧ b < 0`


## Citations

- Daniel Toupin (2026), *s = Δ: The Riemann CFT*. Its relation to this article is selector programme. Unpublished GPP preprint (v12 at 2026-12-16 record); arXiv/DOI unknown — audit flag.

## Reading path

[s = Δ](../concepts/s-equals-delta.md) · [e_corr sewing identity](../concepts/e-corr-sewing-identity.md) · [COVERAGE](../COVERAGE.md)

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (fetched via GitHub API, 2026-12-18). Lean names verified against that tree.*
