# ShadowSectorNoSelector

*Module `GppVerify/NoGo/ShadowSectorNoSelector.lean` · topic NoGo · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Proves at block level that every even/odd sector of the three prime-side involutions K, C, J still contains a quartet vector with negative Weil form. A sector is a block, not a selector; Weil positivity and RH remain open.

## Why it matters

Restricting to a symmetry sector cannot remove an off-line quartet's negative square.

## Provenance

- Label: `falsifier-nogo`
- Note: Finite linear algebra only, as stated.
- Authors: Heart of the Cosmos / Golden Physics Project

## Citations

- Heart (2026), GPP-bridge PR #11 filings 6888342648 / 6888360390; audited by Turbo 2026-11-14 (module header)

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppShadowSector.J_eq` (proved): `theorem J_eq (v : Q4) : J v = (conj v.2.1, conj v.1, conj v.2.2.2, conj v.2.2.1)`
- `GppShadowSector.K_invol` (proved): `theorem K_invol (v : Q4) : K (K v) = v`
- `GppShadowSector.C_invol` (proved): `theorem C_invol (v : Q4) : C (C v) = v`
- `GppShadowSector.J_invol` (proved): `theorem J_invol (v : Q4) : J (J v) = v`
- `GppShadowSector.exists_neg_in_every_sector` (proved): `theorem exists_neg_in_every_sector : (∃ v : Q4, K v = v ∧ quartetForm v < 0) ∧ (∃ v : Q4, K v = -v ∧ quartetForm v < 0) ∧ (∃ v : Q4, C v = v ∧ quartetForm v < 0) ∧ (∃ v : Q4, C v = -v ∧ quartetForm v < 0) ∧ (∃ v : Q4, J v = v ∧ quartetForm v < 0) ∧ (∃ v : Q4, J v = -v ∧ quartetForm v < 0)`
- `GppShadowSector.online_nonneg` (proved): `theorem online_nonneg (a : ℂ) : 0 ≤ (a * conj a).re`

Declarations in module at pin: 11 (6 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
