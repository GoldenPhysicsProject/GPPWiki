# ECorrSewingSelector

*Module `GppVerify/RiemannHypothesis/ECorrSewingSelector.lean`, namespace `GppECorrSewingSelector`.*

**Provenance:** `definition-construction` (even representative by symmetrization) inside the GPP-native selector problem.

**Aliases / search terms:** even representative, evenness first sewing structure


## Purpose

The annihilator class does not select `rhoBar`: odd perturbations are invisible to core profiles. The first sewing structure is evenness. `rhoBar` is even (`rhoBar_even`), the odd counterexample is not (`odd_counterexample_not_even`), and every weight in the class has an even representative in the class (`exists_even_representative`) by symmetrization, which changes nothing against even core profiles.

## Place in the whole

This module identifies evenness as the first sewing structure, and it shows that every weight class has an even representative.

## Main results

- `GppECorrSewingSelector.rhoBar_even` — `theorem rhoBar_even (r : ℝ) : rhoBar (-r) = rhoBar r`
- `GppECorrSewingSelector.odd_counterexample_not_even` — `theorem odd_counterexample_not_even : ¬ ∀ r : ℝ, rhoBar (-r) + (-r) / (1 + (-r) ^ 2) = rhoBar r + r / (1 + r ^ 2)`
- `GppECorrSewingSelector.evenPart_even` — `theorem evenPart_even (w : ℝ → ℝ) (r : ℝ) : evenPart w (-r) = evenPart w r`
- `GppECorrSewingSelector.evenPart_rhoBar` — `theorem evenPart_rhoBar : evenPart rhoBar = rhoBar`
- `GppECorrSewingSelector.exists_even_representative` — `theorem exists_even_representative (w : ℝ → ℝ) (hw : ECorrWeight w) (hint : ∀ f : WindowCore, Integrable (fun r : ℝ => w r * ‖hline f.1 r‖ ^ 2)) (hintE : ∀ f : WindowCore, Integrable (fun r : ℝ => evenPart w r * ‖hline f.1 r‖ ^ 2)) : ∃ w' :`


## Citations

- Daniel Toupin (2026), *s = Δ: The Riemann CFT*. Its relation to this article is selector programme. Unpublished GPP preprint (v12 at 2026-12-16 record); arXiv/DOI unknown — audit flag.

## Reading path

[s = Δ](../concepts/s-equals-delta.md) · [e_corr sewing identity](../concepts/e-corr-sewing-identity.md) · [COVERAGE](../COVERAGE.md)

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (fetched via GitHub API, 2026-12-18). Lean names verified against that tree.*
