# The shadow transform

*Topic: CelestialHolography. Source pinned at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Statements below are stated at the scope the Lean declarations prove; named hypotheses and open items are labelled as such.*


The shadow transform sends a scalar conformal primary of dimension Δ to one
of dimension d − Δ. GPPVerify formalizes it at two levels. At the level of
labels, `conformalShadow d Δ = d − Δ` is an involution
(`conformalShadow_involutive`), and it agrees with complex conjugation
exactly on the principal-series axis Re Δ = d/2
(`conformalShadow_eq_conj_iff`). The associated anti-linear reflection
Δ ↦ d − conj(Δ) fixes that axis pointwise (`antiLinearShadow_fixed_iff`);
the distinction matters, because the holomorphic shadow pairs opposite
spectral points while the anti-linear reflection fixes the admissible axis.

At the level of operators, `GppPSSShadowTransform.shadow` is the non-local
integral operator of Pasterski–Shao (arXiv:1705.01027, equation (2.20)),
with kernel |w − w′|^(−2(d−Δ)) and the paper's gamma-function
normalization. Two covariance statements are proved unconditionally, for
every function: translation covariance (`shadow_translate`) and dilation
covariance with the shadow weight (`shadow_dilate`), which is the sense in which the output carries dimension d − Δ. Both rest only
on invariance and scaling of Lebesgue measure, so they hold even where the
integral does not converge, both sides then being zero in Lean's convention.

What is not proved in that module is the kernel identity (2.23) of the same
paper, the integral evaluation that identifies the shadow of a massless
primary wavefunction. It is carried as the named proposition
`ShadowKernelIdentity d`, stated but not asserted, and
`shadow_masslessPrimary_of_kernelIdentity` derives the massless form of
(2.24) from it as an explicit hypothesis, for Re Δ < d/2 and forward
timelike X. Inversions (special conformal transformations) are not treated
in the module. The blueprint's shadow-discontinuity chapter
records that the identification of a shadow discontinuity with a loop
integrand is an open stub, with only elementary ingredients proved; the
encyclopedia records it at that scope.

The provenance of this article is GPP formalization of known result; conjecture/named open proposition (ShadowKernelIdentity; shadow-discontinuity identification).

## Citations
- S. Pasterski and S.-H. Shao (2017), *Conformal basis for flat space amplitudes*. Phys. Rev. D 96 (2017) 065022; arXiv:1705.01027.
- Daniel Toupin (Golden Physics Project) (2026), *Loop Integrands Hidden in Trees: Explicit Extraction by Double Shadow Discontinuities*. It is cited in blueprint/src/web.tex, Celestial Holography chapter (Aug. 2026).
