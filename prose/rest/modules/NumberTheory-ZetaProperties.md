# ZetaProperties

*Module `GppVerify/NumberTheory/ZetaProperties.lean` · topic NumberTheory · pinned commit `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`.*

## What it is

Collects zeta facts available from Mathlib: trivial zeros, functional-equation symmetry of zeros, and Re(s)=1/2 as the unique fixed line of s↦1−s.

## Why it matters

It grounds the programme's zeta language in library theorems.

## Provenance

- Label: `external-imported`
- Note: Content is Mathlib's zeta theory restated/collected; no new zeta theorem claimed.
- Authors: Golden Physics Project (collection)

## Citations

- Mathlib (version cited in source: 4.19.0 in header; tree pin Mathlib v4.33.1 per other headers), riemannZeta API; DOI unknown

## Main results (exact names, quoted statements)

Hypotheses are those named in each quoted statement; a result with a hypothesis binder is conditional on it. Stub entries are labelled and are not proved results.

- `GppZeta.riemannXi_def_eq` (proved): `lemma riemannXi_def_eq (s : ℂ) : GppFE.riemannXi s = (1/2) * s * (s - 1) * completedRiemannZeta s`
- `GppZeta.critical_line_unique_fixed_locus` (proved): `lemma critical_line_unique_fixed_locus : ∀ s : ℂ, starRingEnd ℂ s = 1 - s ↔ s.re = 1/2`
- `GppZeta.shadow_fixed_locus_is_critical_line` (proved): `lemma shadow_fixed_locus_is_critical_line : ∀ s : ℂ, (2 : ℂ) - s = s ↔ s.re = 1 ∧ s.im = 0`
- `GppZeta.principal_series_shadow_eq_conj` (proved): `lemma principal_series_shadow_eq_conj (t : ℝ) : let s : ℂ`
- `GppZeta.trivial_zero_outside_critical_strip` (proved): `lemma trivial_zero_outside_critical_strip (n : ℕ) (hn : n ≠ 0) : (-(2 * (n : ℂ))).re < 0`
- `GppZeta.xi_zero_iff_zeta_zero` (proved): `lemma xi_zero_iff_zeta_zero (s : ℂ) (hs_ne_zero : s ≠ 0) (hs_ne_one : s ≠ 1) (hGamma : Gammaℝ s ≠ 0) : GppFE.riemannXi s = 0 ↔ riemannZeta s = 0`
- `GppZeta.xi_zeros_symmetric` (proved): `lemma xi_zeros_symmetric (s : ℂ) (hzero : GppFE.riemannXi s = 0) : GppFE.riemannXi (1 - s) = 0`
- `GppZeta.critical_strip_symmetric` (proved): `lemma critical_strip_symmetric (s : ℂ) (h : 0 < s.re ∧ s.re < 1) : 0 < (1 - s).re ∧ (1 - s).re < 1`
- `GppZeta.off_critical_zero_gives_pair` (proved): `lemma off_critical_zero_gives_pair (s : ℂ) (hcrit : s.re ≠ 1/2) : (1 - s).re ≠ s.re`
- `GppZeta.rh_zeros_on_critical_line` (proved): `theorem rh_zeros_on_critical_line (rh : RiemannHypothesis) (s : ℂ) (hzero : riemannZeta s = 0) (hstrip : 0 < s.re ∧ s.re < 1) : s.re = 1/2`
- `GppZeta.rh_partner_on_critical_line` (proved): `theorem rh_partner_on_critical_line (rh : RiemannHypothesis) (s : ℂ) (hzero : riemannZeta s = 0) (hstrip : 0 < s.re ∧ s.re < 1) : (1 - s).re = 1/2`
- `GppZeta.re_eq_zero_not_mem_critical_strip` (proved): `theorem re_eq_zero_not_mem_critical_strip {s : ℂ} (hs_re : s.re = 0) : ¬ (0 < s.re ∧ s.re < 1)`

Declarations in module at pin: 13 (12 theorem/lemma, 0 stub).

---
*Source pinned: GPPVerify `main` at `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Names and statements from the extraction at the same pin; purpose and provenance audited against the module header fetched via GitHub API.*
