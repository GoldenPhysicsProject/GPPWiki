# The e_corr sewing identity

**Provenance:** `gpp-native-novel` (e_corr formulation, operator weight, identified equivalence class) + `falsifier-nogo` (constant-weight refutation, selector no-gos) + `conjecture-open` (deriving the three adjoined items / sewing operator selection).

**Aliases / search terms:** e_corr, sewing identity, constant weight refuted, operator weight, annihilator class, selector no-go, ρ̄


## What it says
e_corr is the sewing identity at the centre of the s = Δ identification: the equality, on the pole-killed window core, between the arithmetic (zero-side) pairing and the celestial pairing of the d = 1 theory. Both pairings are spectral integrals against ‖h_f(r)‖² over the principal line; the question is what weight the celestial side carries. The arithmetic weight is ρ̄(r) = Re ψ(1/4 + ir/2) − log π.

Three facts structure the current state:

1. **Constant weight is refuted.** No single constant κ makes the celestial pairing with weight κ equal the arithmetic pairing on the whole core. Numerically the ρ̄-weighted to unweighted ratio moves with the test function (1.976, 1.283, 0.877 at window lengths 0.2, 0.4, 0.6), and the refutation is proved in Lean: `GppEcorrNoConstant.no_constant_celestial_weight` shows no constant C and no window length L > 0 works on the whole pole-killed class.
2. **The weight is an operator weight.** The celestial side carries a weight function w(r), the spectral density of the sewing operator, and e_corr is equality against that weight (`GppECorrOperatorWeight.ECorrWeight`). At w = ρ̄ the identity holds outright (`eCorrWeight_rhoBar`). The identified object from core data alone is an equivalence class: `ECorrWeight w` holds exactly when w − ρ̄ annihilates every core profile (`ecorrWeight_iff_annihilator`), and literal a.e. uniqueness is false (odd perturbations are invisible).
3. **Selector no-gos, at exact scope.** The conditions that do *not* select ρ̄ from its annihilator class are the following, and each one is proved with an explicit witness: evenness + continuity + logarithmic growth (witness ρ̄ + cos r, `ECorrEvenAnnihilator`); any two linear packet functionals (`ECorrFinitePacketNoGo`); evenness + entire extension + polynomial growth in the strip |Im z| ≤ 1/2 at any exponent (witness cos r again, `ECorrPaleyWienerFalsifier`). These are statements about the annihilator class and the named conditions. Selecting data must come from the sewing operator itself, at lags at or beyond log 2 where the primes enter; see [prime sewing and the log 2 onset](prime-sewing-log2-onset.md).

The sewing form itself is a concrete object: `SewingFormSpec` defines Q_spec with truncated weight w_N(r) = ρ̄(r) − Σ_{n≤N} 2(Λ(n)/√n)cos(r log n), proves its spectral and lag faces agree (`Qspec_eq_Qlag`) and that enlarging the truncation past the window does not change it (`Qspec_consistent`). Identifying its prime part with ζ's Euler factors takes three adjoined items — unitary local characters, global compatibility α_p = p^{iτ}, and τ = 0 — and `SewingAdjunctionIndependence` proves each is independent of the package below it, with explicit countermodels. Those three items are what remains to derive rather than adjoin; s = Δ is not conditional, the derivation is incomplete.

## Exact status
The following items are proved: the constant-weight refutation, operator-weight formulation, annihilator-class identification, the three selector no-gos above, the sewing form and its two faces, independence of the three adjoined items. The following item remains open: deriving the three adjoined items from the d = 1 package, that is, constructing the sewing operator whose spectral density is ρ̄.

## Key Lean names
- `GppEcorrNoConstant.no_constant_celestial_weight`
- `GppECorrOperatorWeight.ECorrWeight`, `.eCorrWeight_rhoBar`, `.eCorrWeight_const`
- `GppECorrWeightUniqueness.ecorrWeight_iff_annihilator`, `.exists_ecorrWeight_not_ae_rhoBar`
- `GppECorrEvenAnnihilator.exists_ecorrWeight_even_continuous_logGrowth_not_ae_rhoBar`
- `GppECorrFinitePacketNoGo.exists_ecorrWeight_even_continuous_logGrowth_packetValues_eq_not_ae_rhoBar`
- `GppECorrPaleyWienerFalsifier.paleyWienerAnnihilatorExists`, `.selector_intersection_nontrivial`
- `GppSewingFormSpec.Qspec`, `.Qspec_eq_Qlag`, `.Qspec_consistent`, `.LocalUnitary`, `.GlobalCompat`, `.ArchTrivial`
- `GppSewingAdjunctionIndependence.localUnitary_not_globalCompat`, `.globalCompat_not_archTrivial`


## Citations

- Daniel Toupin (2026), *s = Δ: The Riemann CFT*. Its relation to this article is e_corr in the s = Δ programme. Unpublished GPP preprint (v12 at 2026-12-16 record); arXiv/DOI unknown — audit flag.
- John Tate (1950), *Fourier Analysis in Number Fields and Hecke's Zeta Functions*. Its relation to this article is Tate functionals: adjoined level 1.

## Reading path
[s = Δ](s-equals-delta.md) → modules `EcorrNoConstantWeight`, `ECorrOperatorWeight`, `ECorrWeightUniqueness`, `SewingFormSpec`, `SewingAdjunctionIndependence`.


---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (fetched via GitHub API, 2026-12-18). Lean names verified against that tree.*
