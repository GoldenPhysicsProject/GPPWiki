# HalfFlipMatrix

*Module `GppVerify/QuantumInformation/HalfFlipMatrix.lean` · topic QuantumInformation · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Proves by exact finite matrix computation that SWAP on ℂ²⊗ℂ² has the antisymmetric singlet as a −1 eigenvector and is not positive semidefinite in Mathlib's predicate.

## Why it matters

This negative direction is the obstruction behind transpose not being completely positive.

## Provenance

- Label: `gpp-formalization-known`
- Note: Finite computation; half-flip framing is Daniel's proposition.
- Authors: Daniel Toupin / Golden Physics Project

## Citations

- Toupin, D. (year unknown), The Half-Flip Proposition, Proposition 2.2 (cited in module header); arXiv/DOI unknown

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppHalfFlipMatrix.SWAP_mulVec_psi` (proved): `theorem SWAP_mulVec_psi : SWAP.mulVec psi = -psi`
- `GppHalfFlipMatrix.psi_ne_zero` (proved): `theorem psi_ne_zero : psi ≠ 0`
- `GppHalfFlipMatrix.SWAP_has_negative_eigenvector` (proved): `theorem SWAP_has_negative_eigenvector : ∃ v : (Fin 2 × Fin 2) → ℂ, v ≠ 0 ∧ SWAP.mulVec v = (-1 : ℂ) • v`
- `GppHalfFlipMatrix.swap_not_posSemidef` (proved): `theorem swap_not_posSemidef : ¬ SWAP.PosSemidef`

Declarations in module at pin: 6 (4 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
