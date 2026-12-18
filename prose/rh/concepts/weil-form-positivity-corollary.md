# The Weil form and positivity as corollary, not route

**Provenance:** `gpp-formalization-known` (Weil/Bombieri criterion, finite paired form) read in GPP as corollary of `gpp-native-novel` s = Δ identification — positivity is not the route.

**Aliases / search terms:** Weil positivity, Weil criterion, Bombieri refinement, paired form, positivity as corollary


## What it says
Weil's positivity criterion says the Riemann Hypothesis is equivalent to a quadratic form built from the zeros being positive semidefinite. In the GPP programme positivity is a corollary of the identification, not the route to it: the organising frame is s = Δ and unitarity of the principal series, and Weil positivity is what that structure looks like read through the zero-side pairing. Positivity lives at the fixed locus of the involution, for exactly the self-dual data.

## Exact status in Lean
The finite criterion is proved as an equivalence: `GppWeilCriterion.rh_iff_weil_pairedForm_nonneg` states that every nontrivial zero is on Re = 1/2 if and only if the paired form Σ conj(c(ιρ))c(ρ), with ιρ = 1 − conj(ρ), is nonnegative on every finite subset of zeros. The mechanism is `involution_fixed_of_pairedForm_nonneg`: positivity on all finite subsets forces every point to be a fixed point of the involution. The identification route reaches the same positivity from the other side: `GppShadowTheory.arp_of_identification` derives arithmetic reflection positivity from a reflection-positive shadow theory isomorphic to the arithmetic model, and `modelIdentification_iff_arp` records the equivalence. Haar-side positivity (convolution squares are positive-type) is developed in `HaarPositivityWeil` at the scope stated there.

## Key Lean names
- `GppWeilCriterion.pairedForm`, `.involution_fixed_of_pairedForm_nonneg`, `.rh_iff_weil_pairedForm_nonneg`, `.rh_of_weil_pairedForm_nonneg`
- `GppShadowTheory.arp_of_identification`, `.shadowZeta_reflectionPositive_iff_arp`
- `GppHaarPositivityWeil.PositiveType`, `.const_one_positive_type`, `.positive_type_at_zero`


## Citations

- André Weil (1952), *Sur les 'formules explicites' de la théorie des nombres premiers*. Its relation to this article is original criterion.
- E. Bombieri (2000), *Remarks on Weil's Quadratic Functional in the Theory of Prime Numbers, I* — https://www.bdim.eu/item?id=RLIN_2000_9_11_3_183_0. Its relation to this article is refinement named in module record. Module record names Bombieri's refinement of Weil's criterion.
- Enderalp Yakaboylu (year unknown), *Nontrivial Riemann Zeros as Spectrum* — arXiv:2408.15135. Its relation to this article is finite paired-form content cited in module. Module cites Theorem 5.1 + Proposition 5.3, arXiv:2408.15135v14 (blueprint also cites v15); year unknown in record — audit flag.
- Daniel Toupin (2026), *s = Δ: The Riemann CFT*. Its relation to this article is corollary reading. Unpublished GPP preprint (v12 at 2026-12-16 record); arXiv/DOI unknown — audit flag.

## Reading path
[Shadow involution](shadow-involution-fixed-line.md) → [s = Δ](s-equals-delta.md) → modules `WeilPositivityCriterion`, `HaarPositivityWeil`.


---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e` (fetched via GitHub API, 2026-12-18). Lean names verified against that tree.*
