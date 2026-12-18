# ECorrFinitePacketNoGo

*Module `GppVerify/RiemannHypothesis/ECorrFinitePacketNoGo.lean`, namespace `GppECorrFinitePacketNoGo`.*

**Provenance:** `falsifier-nogo` — no two linear packet functionals select ρ̄; lags ≥ log 2 invisible to the core.

**Aliases / search terms:** finite packet no-go, screening onset log 2, cos(vr) annihilator


## Purpose

`ECorrEvenAnnihilator` showed that evenness, continuity and logarithmic growth do not select `rhoBar` from the annihilator class (witness `rhoBar + cos`). This module shows the same for any choice of two linear packet functionals on weights.

## Place in the whole

No two linear packet functionals select ρ̄; lags ≥ log 2 are invisible to the core.

## Main results

- `GppECorrFinitePacketNoGo.integrable_bdd_mul_profile` — `theorem integrable_bdd_mul_profile {u : ℝ → ℝ} (hu : Continuous u) (hb : ∃ C : ℝ, ∀ r : ℝ, |u r| ≤ C) (f : WindowCore) : Integrable (fun r : ℝ => u r * ‖hline f.1 r‖ ^ 2)`
- `GppECorrFinitePacketNoGo.autocorr_core_lag_ge` — `theorem autocorr_core_lag_ge (f : WindowCore) {v : ℝ} (hv : Real.log 2 ≤ v) : autocorr f.1 v = 0`
- `GppECorrFinitePacketNoGo.cos_mul_annihilator` — `theorem cos_mul_annihilator {v : ℝ} (hv : Real.log 2 ≤ v) : Annihilator (fun r : ℝ => Real.cos (v * r))`
- `GppECorrFinitePacketNoGo.modes_apply` — `theorem modes_apply (c : Fin 3 → ℝ) (r : ℝ) : modes c r = c 0 * Real.cos r + c 1 * Real.cos (2 * r) + c 2 * Real.cos (3 * r)`
- `GppECorrFinitePacketNoGo.modes_even` — `theorem modes_even (c : Fin 3 → ℝ) (r : ℝ) : modes c (-r) = modes c r`
- `GppECorrFinitePacketNoGo.modes_continuous` — `theorem modes_continuous (c : Fin 3 → ℝ) : Continuous (modes c)`
- `GppECorrFinitePacketNoGo.modes_bound` — `theorem modes_bound (c : Fin 3 → ℝ) (r : ℝ) : |modes c r| ≤ |c 0| + |c 1| + |c 2|`
- `GppECorrFinitePacketNoGo.modes_annihilator` — `theorem modes_annihilator (c : Fin 3 → ℝ) : Annihilator (modes c)`
- `GppECorrFinitePacketNoGo.exists_remainingFreedom_even_continuous_bounded_not_ae_zero` — `theorem exists_remainingFreedom_even_continuous_bounded_not_ae_zero (S : TwoPacketSelector) : ∃ u : ℝ → ℝ, RemainingFreedom S u ∧ (∀ r : ℝ, u (-r) = u r) ∧ Continuous u ∧ (∃ C : ℝ, ∀ r : ℝ, |u r| ≤ C) ∧ ¬ (u =ᵐ[MeasureTheory.volume] 0)`
- `GppECorrFinitePacketNoGo.exists_ecorrWeight_even_continuous_logGrowth_packetValues_eq_not_ae_rhoBar` — `theorem exists_ecorrWeight_even_continuous_logGrowth_packetValues_eq_not_ae_rhoBar (S : TwoPacketSelector) : ∃ w : ℝ → ℝ, ECorrWeight w ∧ (∀ r : ℝ, w (-r) = w r) ∧ Continuous w ∧ (∃ C : ℝ, ∀ r : ℝ, |w r| ≤ C + Real.log (2 + |r|)) ∧ packetVa`


## Citations

- Daniel Toupin (2026), *s = Δ: The Riemann CFT*. Its relation to this article is selector no-gos / prime sewing. Unpublished GPP preprint (v12 at 2026-12-16 record); arXiv/DOI unknown — audit flag.

## Reading path

[s = Δ](../concepts/s-equals-delta.md) · [e_corr sewing identity](../concepts/e-corr-sewing-identity.md) · [COVERAGE](../COVERAGE.md)

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (fetched via GitHub API, 2026-12-18). Lean names verified against that tree.*
