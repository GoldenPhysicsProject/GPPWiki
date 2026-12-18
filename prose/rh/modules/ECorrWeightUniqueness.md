# ECorrWeightUniqueness

*Module `GppVerify/RiemannHypothesis/ECorrWeightUniqueness.lean`, namespace `GppECorrWeightUniqueness`.*

**Provenance:** `gpp-native-novel` (annihilator-class characterization) + `falsifier-nogo` (literal a.e. uniqueness false).

**Aliases / search terms:** annihilator class, weight uniqueness, odd perturbations invisible


## Purpose

Core profiles are even in frequency, so every odd perturbation of the weight is invisible to every core profile. Literal a.e. uniqueness of the weight is therefore false (`exists_ecorrWeight_not_ae_rhoBar`): `rhoBar + r / (1 + r ^ 2)` satisfies `ECorrWeight` and is not a.e. equal to `rhoBar`.

## Place in the whole

The exact identified object is the annihilator equivalence class of ρ̄.

## Main results

- `GppECorrWeightUniqueness.profile_even` — `theorem profile_even (g : ℝ → ℝ) (r : ℝ) : ‖hline g (-r)‖ ^ 2 = ‖hline g r‖ ^ 2`
- `GppECorrWeightUniqueness.odd_weight_invisible` — `theorem odd_weight_invisible (u : ℝ → ℝ) (hu : ∀ r, u (-r) = -u r) (f : WindowCore) : ∫ r : ℝ, u r * ‖hline f.1 r‖ ^ 2 = 0`
- `GppECorrWeightUniqueness.ecorrWeight_iff_annihilator` — `theorem ecorrWeight_iff_annihilator (w : ℝ → ℝ) (hw : ∀ f : WindowCore, Integrable (fun r : ℝ => w r * ‖hline f.1 r‖ ^ 2)) : ECorrWeight w ↔ Annihilator (fun r => w r - rhoBar r)`
- `GppECorrWeightUniqueness.exists_ecorrWeight_not_ae_rhoBar` — `theorem exists_ecorrWeight_not_ae_rhoBar : ∃ w : ℝ → ℝ, ECorrWeight w ∧ ¬ (w =ᵐ[volume] rhoBar)`


## Citations

- Daniel Toupin (2026), *s = Δ: The Riemann CFT*. Its relation to this article is e_corr identified object. Unpublished GPP preprint (v12 at 2026-12-16 record); arXiv/DOI unknown — audit flag.

## Reading path

[s = Δ](../concepts/s-equals-delta.md) · [e_corr sewing identity](../concepts/e-corr-sewing-identity.md) · [COVERAGE](../COVERAGE.md)

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (fetched via GitHub API, 2026-12-18). Lean names verified against that tree.*
