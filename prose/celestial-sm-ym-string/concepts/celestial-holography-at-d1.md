# Celestial holography at d = 1

*Topic: CelestialHolography. Source pinned at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Statements below are stated at the scope the Lean declarations prove; named hypotheses and open items are labelled as such.*


In GPPVerify the shadow involution is formalized first in general boundary
dimension: for a scalar conformal weight Δ and real dimension d, the shadow
label is d − Δ (`GppConformalShadowPrincipalSeries.conformalShadow`). The
case d = 1 is the arithmetic specialization. There the shadow is
Δ ↦ 1 − Δ, and `one_dimensional_shadow_eq_arithmetic` identifies it with the
reflection s ↦ 1 − s familiar from the functional equation of the completed
zeta function. Its principal-series axis, the locus where the shadow equals
complex conjugation, is Re Δ = 1/2
(`one_dimensional_shadow_eq_conj_iff`,
`arithmetic_antiLinearShadow_fixed_iff`).

Two conventions must not be conflated. Under the dictionary Δ = 2s used in
several modules, the same reflection becomes the two-dimensional celestial
shadow Δ ↦ 2 − Δ, whose principal axis is Re Δ = 1
(`doubled_arithmetic_shadow_eq_two_dimensional`,
`critical_line_iff_two_dimensional_principal`,
`GppPrincipalShadow.shadow_eq_conj_iff`). The d = 1 statement and the d = 2
statement are equivalent under that doubling; neither is a different claim
about zeros. The modules in this cluster prove representation-theoretic and
analytic identities about labels, dilations, and temperedness. They do not,
by themselves, locate any zeta zero: where a zero conclusion appears, the
bridge that would place zeros on the axis is an explicit hypothesis, as in
`GppArithmeticTemperedPrincipalSeries.all_strip_zeros_principal_of_tempered_bridge`.

The directory as a whole is much larger than this entry point: at the pinned
commit `GppVerify/CelestialHolography/` contains 345 Lean modules, covering
Penrose and ambitwistor geometry, state sums, Fourier and shadow-diamond
constructions, and arithmetic defect files besides the shadow and
principal-series core described here. This batch covers the core; the
remaining clusters are listed as gaps in `COVERAGE.md`.

The provenance of this article is GPP formalization of known result (shadow/principal-series identities); GPP-native dictionary framing (conservative, audit flag: novelty of framing not assessed here).

## Citations
- S. Pasterski and S.-H. Shao (2017), *Conformal basis for flat space amplitudes*. Phys. Rev. D 96 (2017) 065022; arXiv:1705.01027.
- S. Pasterski, S.-H. Shao and A. Strominger (2017), *Flat space amplitudes and conformal symmetry of the celestial sphere*. Phys. Rev. D 96 (2017) 065026; arXiv:1701.00049.
- A. W. Knapp and E. M. Stein (1971), *Intertwining operators for semisimple groups*. Ann. of Math. (2) 93 (1971), 489-578.
