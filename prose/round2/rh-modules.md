# GPPWiki round 2 — RH modules report

This report covers the fifty largest generated module entries in the RiemannHypothesis topic at the pinned GPPVerify commit 29eb87b7, ordered by declaration_count descending with the source file order retained inside ties.

The batch covers 2263 declarations in total, comprising 1726 proved declarations, 529 definitions, and 8 stubs.

Every entry was written from the module record in module-entries.json cross-referenced against the names, statements, statuses, and docstrings of its declaration_slugs in entries.json.

No slug in this batch appears in the existing prose files under entries/prose, and no existing script in gppwiki-build was executed.

## Provenance labels

- classical-transcribed: 1 entry.
- definition-construction: 10 entries.
- falsifier-nogo: 6 entries.
- gpp-formalization-known: 7 entries.
- numerical-evidence: 3 entries.
- stub: 1 entry.
- unclassified-audit-pending: 22 entries.

The unclassified-audit-pending label is used wherever the module mixes GPP definitions with proved statements whose external provenance has not been audited declaration by declaration.

No entry is labelled gpp-native-novel, because the record supplied for this batch does not by itself support a module-level novelty claim.

## Citations

The batch contains 10 citations in total.

Each citation records only an attribution that appears in the module record or in a declaration docstring, and every bibliographic field that the record does not supply is null.

- gpp-verify-riemann-hypothesis-idele-q: Fujisaki. The docstring of compactSpace_A1_quotient names Fujisaki's lemma for the rationals, and the record gives no year or title for the source.
- gpp-verify-riemann-hypothesis-golden-mobius-audit: Suzuki. Declaration docstrings name the canonical Suzuki boundary pair and the Suzuki ratio, and the record gives no year or title for the source.
- gpp-verify-riemann-hypothesis-heart-fermion-fold: Alpöge; 2026. The docstring of lam_pos_of_RH attributes the RiemannHypothesis theorem to Alpöge with the year 2026 and states that it is taken as an explicit hypothesis because it is not in GPPVerify, and the record gives no title.
- gpp-verify-riemann-hypothesis-bt-sigma-euler-skeleton: Tate. Docstrings name Tate's vector and Tate's unramified local integral in valuation form, and the record gives no year or title for the source.
- gpp-verify-riemann-hypothesis-polya-phi-xi: Pólya. Docstrings name Pólya's Phi function, and the record gives no year or title for the source.
- gpp-verify-riemann-hypothesis-heart-spread-average: authors unknown in the record; doi 10.5281/zenodo.24410863. The DOI is recorded in module-entries.json for this module, and the record gives no authors, year, or title for it.
- gpp-verify-riemann-hypothesis-bt-sigma-local-euler: Tate. Docstrings name Tate's unramified vector and the Tate coupling, and the record gives no year or title for the source.
- gpp-verify-riemann-hypothesis-tate-idele-integral: Tate. Declaration names and docstrings refer to the Tate integrand and the Tate zeta integral, and the record gives no year or title for the source.
- gpp-verify-riemann-hypothesis-schwartz-tate-local-fe: Tate. The module name records the Tate local functional equation, and the record gives no year or title for the source.
- gpp-verify-riemann-hypothesis-polya-phi: Pólya. Docstrings name Pólya's Phi function, and the record gives no year or title for the source.

All other entries have an empty citation list, because neither the module record nor the declaration docstrings supplied a citable attribution for them.

## Self-audit

The output was checked programmatically for exactly fifty entries, for the exact output key set on every entry, for applies_to module and entry_state draft on every entry, for provenance labels inside the supplied enum, and for the exact citation key set on every citation.

The batch order was checked against the fifty largest generated RiemannHypothesis modules by declaration_count, and the slug set was checked for overlap against every existing prose file.

Hypotheses that carry conclusions are named in the prose, including StripData, the RiemannHypothesis hypothesis in HeartFermionFold, the WeilEFPremise in QuartetFiniteCore, the graph-limit and shift hypotheses in BTSigmaWPosTheta, the named propositions in FluxBound, and the OnLine hypothesis in ZeroHilbertSpace.

Stub content is stated as stub content in BTSigmaCandidateC1 and FluxBound, and the AdelicPoissonStatement entry states that the full Poisson, inversion, and Plancherel theorems are recorded as proved in companion modules rather than in that module itself.

## Entries

| # | Slug | Declarations | Proved | Definitions | Stubs | Provenance label | Citations |
| --- | --- | ---: | ---: | ---: | ---: | --- | ---: |
| 1 | gpp-verify-riemann-hypothesis-gwef-interp | 102 | 74 | 28 | 0 | unclassified-audit-pending | 0 |
| 2 | gpp-verify-riemann-hypothesis-bt-sigma-candidate-c1 | 75 | 62 | 12 | 1 | falsifier-nogo | 0 |
| 3 | gpp-verify-riemann-hypothesis-idele-q | 74 | 48 | 26 | 0 | gpp-formalization-known | 1 |
| 4 | gpp-verify-riemann-hypothesis-causal-norm-bounds | 65 | 58 | 7 | 0 | unclassified-audit-pending | 0 |
| 5 | gpp-verify-riemann-hypothesis-golden-mobius-audit | 64 | 43 | 21 | 0 | falsifier-nogo | 1 |
| 6 | gpp-verify-riemann-hypothesis-window-ball | 61 | 37 | 24 | 0 | definition-construction | 0 |
| 7 | gpp-verify-riemann-hypothesis-cayley-dickson | 58 | 27 | 31 | 0 | classical-transcribed | 0 |
| 8 | gpp-verify-riemann-hypothesis-far-bump-moment-cancellation | 57 | 47 | 10 | 0 | unclassified-audit-pending | 0 |
| 9 | gpp-verify-riemann-hypothesis-heart-fermion-fold | 57 | 51 | 6 | 0 | unclassified-audit-pending | 1 |
| 10 | gpp-verify-riemann-hypothesis-mellin-twist-weil | 54 | 47 | 7 | 0 | unclassified-audit-pending | 0 |
| 11 | gpp-verify-riemann-hypothesis-cutkosky-weil-bridge | 53 | 39 | 14 | 0 | unclassified-audit-pending | 0 |
| 12 | gpp-verify-riemann-hypothesis-bt-sigma-w-pos-escape | 50 | 40 | 10 | 0 | falsifier-nogo | 0 |
| 13 | gpp-verify-riemann-hypothesis-causal-transforms | 50 | 44 | 6 | 0 | unclassified-audit-pending | 0 |
| 14 | gpp-verify-riemann-hypothesis-heart-landau-window | 49 | 42 | 7 | 0 | unclassified-audit-pending | 0 |
| 15 | gpp-verify-riemann-hypothesis-bt-sigma-euler-skeleton | 47 | 29 | 18 | 0 | unclassified-audit-pending | 1 |
| 16 | gpp-verify-riemann-hypothesis-interval-enclosure | 47 | 25 | 22 | 0 | definition-construction | 0 |
| 17 | gpp-verify-riemann-hypothesis-polya-phi-xi | 47 | 45 | 2 | 0 | gpp-formalization-known | 1 |
| 18 | gpp-verify-riemann-hypothesis-adelic-finite-fourier | 46 | 42 | 4 | 0 | unclassified-audit-pending | 0 |
| 19 | gpp-verify-riemann-hypothesis-bump-subspace | 46 | 39 | 7 | 0 | unclassified-audit-pending | 0 |
| 20 | gpp-verify-riemann-hypothesis-heart-spread-average | 45 | 38 | 7 | 0 | unclassified-audit-pending | 1 |
| 21 | gpp-verify-riemann-hypothesis-bt-sigma-local-euler | 44 | 28 | 16 | 0 | unclassified-audit-pending | 1 |
| 22 | gpp-verify-riemann-hypothesis-bt-sigma-doubling | 43 | 32 | 11 | 0 | definition-construction | 0 |
| 23 | gpp-verify-riemann-hypothesis-front-b-dilation-form | 43 | 36 | 7 | 0 | definition-construction | 0 |
| 24 | gpp-verify-riemann-hypothesis-bt-sigma-w-pos-theta | 42 | 30 | 12 | 0 | falsifier-nogo | 0 |
| 25 | gpp-verify-riemann-hypothesis-finite-place-phase-transport | 41 | 37 | 4 | 0 | unclassified-audit-pending | 0 |
| 26 | gpp-verify-riemann-hypothesis-quartet-finite-core | 41 | 36 | 5 | 0 | unclassified-audit-pending | 0 |
| 27 | gpp-verify-riemann-hypothesis-heart-laplace-identity | 40 | 33 | 7 | 0 | unclassified-audit-pending | 0 |
| 28 | gpp-verify-riemann-hypothesis-positive-definite-gns | 40 | 26 | 14 | 0 | gpp-formalization-known | 0 |
| 29 | gpp-verify-riemann-hypothesis-front-b-hilbert-k | 39 | 25 | 14 | 0 | definition-construction | 0 |
| 30 | gpp-verify-riemann-hypothesis-local-parabolic | 39 | 23 | 16 | 0 | gpp-formalization-known | 0 |
| 31 | gpp-verify-riemann-hypothesis-exp-not-tempered | 38 | 28 | 10 | 0 | falsifier-nogo | 0 |
| 32 | gpp-verify-riemann-hypothesis-gamma-plancherel-defect | 38 | 28 | 10 | 0 | unclassified-audit-pending | 0 |
| 33 | gpp-verify-riemann-hypothesis-su11-prime-blaschke | 38 | 35 | 3 | 0 | unclassified-audit-pending | 0 |
| 34 | gpp-verify-riemann-hypothesis-window-block-l036 | 38 | 35 | 3 | 0 | numerical-evidence | 0 |
| 35 | gpp-verify-riemann-hypothesis-heat-trace-criterion | 37 | 32 | 5 | 0 | unclassified-audit-pending | 0 |
| 36 | gpp-verify-riemann-hypothesis-tate-idele-integral | 37 | 32 | 5 | 0 | gpp-formalization-known | 1 |
| 37 | gpp-verify-riemann-hypothesis-front-b-dilation-limit | 36 | 19 | 17 | 0 | definition-construction | 0 |
| 38 | gpp-verify-riemann-hypothesis-schwartz-tate-local-fe | 36 | 35 | 1 | 0 | gpp-formalization-known | 1 |
| 39 | gpp-verify-riemann-hypothesis-digamma-cauchy-convolution | 35 | 32 | 3 | 0 | unclassified-audit-pending | 0 |
| 40 | gpp-verify-riemann-hypothesis-flux-bound | 35 | 4 | 24 | 7 | stub | 0 |
| 41 | gpp-verify-riemann-hypothesis-front-b-embed | 35 | 27 | 8 | 0 | unclassified-audit-pending | 0 |
| 42 | gpp-verify-riemann-hypothesis-pairing-density | 35 | 30 | 5 | 0 | unclassified-audit-pending | 0 |
| 43 | gpp-verify-riemann-hypothesis-adelic-poisson-statement | 34 | 19 | 15 | 0 | definition-construction | 0 |
| 44 | gpp-verify-riemann-hypothesis-box-event-two | 34 | 30 | 4 | 0 | numerical-evidence | 0 |
| 45 | gpp-verify-riemann-hypothesis-zero-hilbert-space | 34 | 24 | 10 | 0 | definition-construction | 0 |
| 46 | gpp-verify-riemann-hypothesis-bn-bilinear | 33 | 27 | 6 | 0 | definition-construction | 0 |
| 47 | gpp-verify-riemann-hypothesis-pairing-density-green | 33 | 26 | 7 | 0 | definition-construction | 0 |
| 48 | gpp-verify-riemann-hypothesis-polya-phi | 33 | 27 | 6 | 0 | gpp-formalization-known | 1 |
| 49 | gpp-verify-riemann-hypothesis-structural-phase-nonuniqueness | 33 | 24 | 9 | 0 | falsifier-nogo | 0 |
| 50 | gpp-verify-riemann-hypothesis-box-initial-numerics | 32 | 29 | 3 | 0 | numerical-evidence | 0 |
