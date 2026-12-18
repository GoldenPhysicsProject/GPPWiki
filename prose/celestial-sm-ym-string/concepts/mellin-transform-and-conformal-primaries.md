# Mellin transform and conformal primary wavefunctions

*Topic: CelestialHolography. Source pinned at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Statements below are stated at the scope the Lean declarations prove; named hypotheses and open items are labelled as such.*


Celestial amplitudes are Mellin transforms in energy: a massless particle
of energy ω becomes a conformal primary of dimension Δ through the kernel
ω^(Δ−1). GPPVerify formalizes the elementary layer of that dictionary in
`GppMellin` and the wavefunction layer in
`GppConformalPrimaryWavefunction`, following Pasterski–Shao
(arXiv:1705.01027) and Pasterski–Shao–Strominger (arXiv:1701.00049).

The kinematic facts are these. Continuous multiplicative self-maps of the
positive reals are exactly the power laws ω ↦ ω^α, for a unique real α
(`power_law_classification`); the module notes that positivity of α, as
sometimes stated, needs an extra hypothesis and is not part of the
classification. The half-density scale shadow (Sf)(x) = x^(−1) f(x^(−1)) is
an involution preserving squared L² mass on (0, ∞)
(`scale_shadow_involutive`, `scale_shadow_norm_sq`), and the Mellin kernel
transports under power substitution with the explicit Jacobian factor
(`mellin_kernel_transport`). The axis computation
`quadratic_transport_axis` records that the substitution exponent sending
1/2 to 1 is uniquely 2, the arithmetic behind Δ = 2s.

For wavefunctions, the null vector q(w) attached to a boundary point is
proved null in the Minkowski form of signature (− + ⋯ +)
(`minkowski_null_vector`). The regularised Mellin transform of the plane
wave is evaluated in closed form: for ε > 0 and Re Δ > 0 it equals
Γ(Δ)(ε − σ i q·X)^(−Δ) (`mellin_planeWave_eq`), via the complex gamma
integral `integral_cpow_mul_cexp_neg_mul_Ioi`, which extends Mathlib's
real-parameter version by analytic continuation in the parameter. The
resulting conformal primary wavefunction satisfies the wave equation
whenever q is null (`box_conformalPrimary`,
`box_conformalPrimary_nullVec`). These are statements about explicit
functions and integrals in general boundary dimension d; scattering
amplitudes, the celestial OPE as an operator statement, and unitarity cuts
are not constructed in these modules.

The provenance of this article is GPP formalization of known result.

## Citations
- S. Pasterski and S.-H. Shao (2017), *Conformal basis for flat space amplitudes*. Phys. Rev. D 96 (2017) 065022; arXiv:1705.01027.
- S. Pasterski, S.-H. Shao and A. Strominger (2017), *Flat space amplitudes and conformal symmetry of the celestial sphere*. Phys. Rev. D 96 (2017) 065026; arXiv:1701.00049.
