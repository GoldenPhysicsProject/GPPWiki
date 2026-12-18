# ECorrOperatorWeight

*Module `GppVerify/RiemannHypothesis/ECorrOperatorWeight.lean`, namespace `GppECorrOperatorWeight`.*

**Provenance:** `gpp-native-novel` formulation (operator weight) + `falsifier-nogo` record (constant-weight conjecture marked false, preserved as regression record) + `numerical-evidence` (ratios).

**Aliases / search terms:** operator weight, ECorrWeight, ρ̄ in class


## Purpose

The constant-weight conjecture for `e_corr` on the pole-killed window core is **false**, explicitly marked so and preserved as the regression record, not silently replaced. Numeric evaluation on explicit pole-killed window functions, which use an even bump basis with the first harmonic adjusted to kill both exponential moments, gives the following values for the ratio of the `ρ̄`-weighted integral to the unweighted integral: `L = 0.2` gives `1.976`, `L = 0.4` gives `1.283`, `L = 0.6` gives `0.877`. The ratio moves with the test function, so no single constant `κ` makes `(1/2π) ∫ (ρ̄(r) - κ) ‖h_f(r)‖² dr = 0` for every core `f`.

## Place in the whole

This module states e_corr in operator-weight form, in which the celestial side carries a weight function w(r).

## Main results

- `GppECorrOperatorWeight.eCorrWeight_iff_integral_identity` — `theorem eCorrWeight_iff_integral_identity (w : ℝ → ℝ) (hw : ∀ f : WindowCore, Integrable (fun r : ℝ => w r * ‖hline f.1 r‖ ^ 2)) : ECorrWeight w ↔ ∀ f : WindowCore, (1 / (2 * Real.pi)) * ∫ r : ℝ, (rhoBar r - w r) * ‖hline f.1 r‖ ^ 2 = 0`
- `GppECorrOperatorWeight.eCorrWeight_rhoBar` — `theorem eCorrWeight_rhoBar : ECorrWeight rhoBar`
- `GppECorrOperatorWeight.eCorrWeight_const` — `theorem eCorrWeight_const (κ : ℝ) : ECorrWeight (fun _ => κ) ↔ ECorrWindow κ`


## Citations

- Daniel Toupin (2026), *s = Δ: The Riemann CFT*. Its relation to this article is operator-weight e_corr. Unpublished GPP preprint (v12 at 2026-12-16 record); arXiv/DOI unknown — audit flag.

## Reading path

[s = Δ](../concepts/s-equals-delta.md) · [e_corr sewing identity](../concepts/e-corr-sewing-identity.md) · [COVERAGE](../COVERAGE.md)

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (fetched via GitHub API, 2026-12-18). Lean names verified against that tree.*
