# SpectralRhoPositivity

*Module `GppVerify/QuantumGravity/SpectralRhoPositivity.lean` · topic QuantumGravity · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Proves strict positivity of the normalized Gamma/Mehler–Fock chamber spectral weights for every real principal-series parameter, including the removable value at the origin.

## Why it matters

A positive spectral density is the kind of input a unitary principal-series interpretation requires.

## Provenance

- Label: `gpp-formalization-known`
- Note: Positivity of the explicit formula is proved; priority/novelty of the chamber formula is not audited here.
- Authors: unknown (audit pending)

## Citations

- GPP spectral-weight programme (module header; primary citation unknown)

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppSpectralRhoPositivity.chamberPoly_pos` (proved): `theorem chamberPoly_pos (k : ℕ) (x : ℝ) : 0 < chamberPoly k x`
- `GppSpectralRhoPositivity.rhoGamma_im_eq_zero` (proved): `theorem rhoGamma_im_eq_zero (k : ℕ) (x : ℝ) : (rhoGamma k x).im = 0`
- `GppSpectralRhoPositivity.rhoGamma_re_pos` (proved): `theorem rhoGamma_re_pos (k : ℕ) (x : ℝ) : 0 < (rhoGamma k x).re`

Declarations in module at pin: 3 (3 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
