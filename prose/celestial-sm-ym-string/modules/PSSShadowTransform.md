# PSSShadowTransform

*Topic: CelestialHolography. Source: `GppVerify/CelestialHolography/PSSShadowTransform.lean` at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Namespace: `GppPSSShadowTransform`.*

The provenance of this module is GPP formalization of known result; conjecture/named open proposition (ShadowKernelIdentity).

## Purpose

The subject of this module is the shadow transform as a non-local integral operator (Pasterski–Shao equation (2.20)) with its gamma normalization, proved translation and dilation covariance, and the massless-primary shadow formula derived from the named kernel identity.

## Main results (exact names)

- `shadowDim_involutive`
- `shadow_translate`
- `shadow_dilate`
- `neg_mink_nullVec_pos`
- `shadow_masslessPrimary_of_kernelIdentity`

## Scope and hypotheses

Covariance is unconditional for every function, by measure invariance and scaling. The kernel identity (2.23) is the named proposition ShadowKernelIdentity, which is stated and not asserted. The theorem shadow_masslessPrimary_of_kernelIdentity takes it as a hypothesis with Re Δ < d/2 and forward timelike X. Inversions are not treated. The search terms for this module are shadow operator, intertwiner, conformal primary.

## Citations
- S. Pasterski and S.-H. Shao (2017), *Conformal basis for flat space amplitudes*. Phys. Rev. D 96 (2017) 065022; arXiv:1705.01027.
