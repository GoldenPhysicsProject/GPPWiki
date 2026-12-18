# Principal series, dilation, and scale

*Topic: CelestialHolography. Source pinned at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Statements below are stated at the scope the Lean declarations prove; named hypotheses and open items are labelled as such.*


The principal series is the axis Re Δ = d/2, and GPPVerify characterizes it
in three equivalent ways in the modules covered here. First, it is where
the shadow equals conjugation (`conformalShadow_eq_conj_iff`). Second, it
is where dilation acts unitarily: for the half-density dilation
(U_a f)(x) = a^(d/2) f(a x) on a d-dimensional inner-product space, the
homogeneous mode |x|^(−Δ) has eigenvalue of modulus a^(d/2 − Re Δ), which
equals 1 for a ≠ 1 exactly when Re Δ = d/2
(`GppHalfDensityDilation.norm_eigen_eq_one_iff`, and
`norm_eigen_eq_one_iff_shadow` for the equivalence with the shadow
condition). The half-density factor is what makes the dilation preserve the
L² norm for every a > 0 (`integral_normSq_dilate`): the Jacobian a^d is
cancelled by the square of a^(d/2). Third, in the arithmetic
specialization, it is where the centered Mellin character is tempered:
`GppArithmeticTemperedPrincipalSeries.centeredTempered_iff_principal`
states that the character u ↦ exp((Re ρ − 1/2)u) defines a tempered
distribution exactly when Re ρ = 1/2, transporting the existing
temperedness criterion into split-signature notation. The former custom
exponential-growth axiom behind that criterion has been retired and proved,
as the module header records.

Under Δ = 2s these become statements about the celestial axis Re Δ = 1:
`GppPrincipalSeriesDilationBridge.celestial_principal_iff_dilation_unitary`
equates it with unit modulus of the half-density-normalized dilation
character at any fixed nontrivial scale, and the companion theorems
classify the off-axis regions as strict amplification (Re Δ > 1) and strict
contraction (Re Δ < 1) for scales a > 1. These are exact algebraic and
analytic identities about characters and modes. They identify the axis; they
do not construct the full physical conformal primary basis, and they assert
nothing about zeta zeros without an additional bridge hypothesis.

The provenance of this article is GPP formalization of known result; GPP-native bridge statements (conservative, audit flag).

## Citations
- S. Pasterski and S.-H. Shao (2017), *Conformal basis for flat space amplitudes*. Phys. Rev. D 96 (2017) 065022; arXiv:1705.01027.
- S. Pasterski, S.-H. Shao and A. Strominger (2017), *Flat space amplitudes and conformal symmetry of the celestial sphere*. Phys. Rev. D 96 (2017) 065026; arXiv:1701.00049.
- A. W. Knapp and E. M. Stein (1971), *Intertwining operators for semisimple groups*. Ann. of Math. (2) 93 (1971), 489-578.
