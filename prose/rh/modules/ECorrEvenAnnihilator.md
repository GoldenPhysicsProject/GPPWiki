# ECorrEvenAnnihilator

*Module `GppVerify/RiemannHypothesis/ECorrEvenAnnihilator.lean`, namespace `GppECorrEvenAnnihilator`.*

**Provenance:** `falsifier-nogo` — evenness + continuity + log growth do not select ρ̄ (witness ρ̄ + cos r).

**Aliases / search terms:** even continuous log-growth no-go, witness rhoBar plus cos


## Purpose

The witness `w r = rhoBar r + cos r` satisfies `ECorrWeight`, is even, continuous and of logarithmic growth, and is not a.e. equal to `rhoBar`.

## Place in the whole

Evenness, continuity and log growth do not select ρ̄ (witness ρ̄ + cos r).

## Main results

- `GppECorrEvenAnnihilator.autocorr_core_lag_one` — `theorem autocorr_core_lag_one (f : WindowCore) : autocorr f.1 1 = 0`
- `GppECorrEvenAnnihilator.cos_annihilator` — `theorem cos_annihilator : Annihilator (fun r : ℝ => Real.cos r)`
- `GppECorrEvenAnnihilator.exists_ecorrWeight_even_continuous_logGrowth_not_ae_rhoBar` — `theorem exists_ecorrWeight_even_continuous_logGrowth_not_ae_rhoBar : ∃ w : ℝ → ℝ, ECorrWeight w ∧ (∀ r : ℝ, w (-r) = w r) ∧ Continuous w ∧ (∃ C : ℝ, ∀ r : ℝ, |w r| ≤ C + Real.log (2 + |r|)) ∧ ¬ (w =ᵐ[MeasureTheory.volume] rhoBar)`


## Citations

- Daniel Toupin (2026), *s = Δ: The Riemann CFT*. Its relation to this article is selector no-gos. Unpublished GPP preprint (v12 at 2026-12-16 record); arXiv/DOI unknown — audit flag.

## Reading path

[s = Δ](../concepts/s-equals-delta.md) · [e_corr sewing identity](../concepts/e-corr-sewing-identity.md) · [COVERAGE](../COVERAGE.md)

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (fetched via GitHub API, 2026-12-18). Lean names verified against that tree.*
