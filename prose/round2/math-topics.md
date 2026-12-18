# GPPWiki round 2 prose report: MATH-TOPICS lane

The batch contains eighty prose records, with twenty records each for the topics NumberTheory, Upstream, QuantumGravity, and NoGo. The records are written to `~/workspace/gppwiki-round2/prose/math-topics.json` as a mapping from slug to prose record, in the same field shape as the existing prose files. The source data were read only from `~/workspace/gppwiki-build/entries/data/entries.json` and `~/workspace/gppwiki-build/entries/data/coverage.json` at the pinned commit 29eb87b7, and no existing gppwiki-build script was executed. Nothing was pushed.

## Selection

Within each topic, generated entries were ranked by the number of dependents recorded in the extracted data, with ties broken by slug, and entries already marked prose-complete in `~/workspace/gppwiki-build/entries/prose/*.json` were skipped. The highest-ranked entries in all four topics are predominantly definitions, because definitions are the declarations that later results depend on, so the batch is predominantly definitional by construction of the ranking rule. Six ranked entries were skipped as trivial accessors or trivial type abbreviations, and the next ranked entries were taken in their place. The skipped entries are `strongly-continuous-unitary-group-map-add` and `strongly-continuous-unitary-group-map-zero` in Upstream, which restate the group law fields of the unitary group structure, `gpp-fs-local-kahler-tangent2` in QuantumGravity, which is a type abbreviation with no recorded docstring, and `gpp-no-go-finite-no-masking-multi-idx-r`, `gpp-shadow-sector-q4`, and `gpp-boundary-u2-e-apply` in NoGo, which are respectively a feature-index abbreviation, a values abbreviation, and an explicit matrix unfolding. The table at the end of this report lists every selected entry with its rank by dependents within its topic, so the selection can be checked against the extracted data directly.

## Provenance and citations

The provenance tally for the batch is seventy-one records labelled definition-construction, six records labelled gpp-formalization-known, and three records labelled unclassified-audit-pending. No record is labelled gpp-native-novel, because no selected record contains evidence that would support a novelty claim. No NoGo record is labelled falsifier-nogo, because none of the selected NoGo statements is itself a no-go or falsifier conclusion, and the two selected proved NoGo statements are positivity lemmas for denominator factors, so labelling them as no-go results would claim more than their statements prove. The six gpp-formalization-known records are the four standard Upstream theorems in the batch and the two classical Gamma and sinh identities in QuantumGravity, and each such record states that basis in its provenance note. The three unclassified-audit-pending records are proved statements whose records supply no provenance or citation that would support a stronger label.

Five citations are recorded across four entries, and every citation comes from the docstring text of its own extracted record. The shadow coupling and the shadow product formula cite the 2026 source named in their docstrings by definition and theorem number, with the title left null because the record does not state it. The shadow product formula additionally cites the Davenport volume named in its docstring, with the year and title exactly as recorded there. The finite-place kernel cites the in-tree location recorded in its docstring, and the digamma definition cites the library Gamma function named in its docstring, with all other bibliographic fields left null. Every other record carries an empty citation list and a provenance note stating that no citation is recorded for the declaration. The authors field of every record is copied exactly from the extracted record, including the empty lists and including one author string that is truncated in the extracted data itself, because correcting that string would invent attribution that the record does not state. Upstream records are described as Mathlib-bound material in their provenance notes, and no authorship or assistance claim is made for any entry beyond what its record states.

## Self-audit

Each explanation was checked against the exact statement and docstring of its extracted record, and each why-it-matters field was checked to claim no more than the statement and the recorded dependents support. Hypotheses are named where the statement has them, including the nonzero prime parameter in the point-count definitions, the nonzero hypothesis in the Gamma modulus identity, the domain membership hypothesis in the orbit differentiability theorem, and the sign hypotheses in the two NoGo positivity lemmas. The Riemann Hypothesis entry and the shadow product formula entry are written as definitions of propositions, and neither entry asserts that the proposition it defines has been proved. The shadow product formula entry records the docstring warning that the product indexing presumes the Riemann Hypothesis for every zero, so the conditional theorems that assume the proposition are not presented as unconditional. The Wiener-Hopf factor entries keep the word candidate from their docstrings, so the definitions are not presented as a proved factorization. The finite-place kernel entry records that the place parameter is free and is not selected to be any particular value. The gamma pair entry records that the docstring describes a positive shift while the signature takes an arbitrary real shift. Every explanation, why-it-matters field, and provenance note is written in complete sentences.

Three limitations of the extracted data shaped the prose and are recorded here for the audit lane. First, the extracted statement of a definition records its signature without its body, so where the docstring gives the defining formula the explanation states that formula, and where neither the statement nor the docstring gives a formula, as for the fermion mode entropy, the glueball evaluation point, the chamber coefficient, and the Hardy leakage, the explanation says that the formula is not reproduced in the extracted statement rather than supplying one from outside the record. Second, a small number of dependents lists in the extracted data contain entries that are plainly unrelated to the declaration, apparently through short-name matching, with the fermion mode entropy and the linear polynomial factor as the clearest examples, so the why-it-matters fields describe the role of each entry in its own module and do not rely on those unrelated dependents. Third, the dependents ranking itself is taken from the extracted data as recorded, including any inflation from the same short-name matching, because the batch rule ranks by the recorded dependents and re-ranking by a corrected graph would be a different batch.

## Selected entries

### NumberTheory

| Rank by dependents | Dependents | Slug | Kind | Status | Provenance | Citations |
|---:|---:|---|---|---|---|---:|
| 1 | 55 | `gpp-zeta-riemann-hypothesis` | def | definition | definition-construction | 0 |
| 2 | 17 | `gpp-bsd-point-count-gen` | def | definition | definition-construction | 0 |
| 3 | 16 | `gpp-bsd-trace-pairing` | def | definition | definition-construction | 0 |
| 4 | 16 | `gpp-bsd-trace-w` | def | definition | definition-construction | 0 |
| 5 | 12 | `gpp-ramanujan-csigma` | def | definition | definition-construction | 0 |
| 6 | 10 | `gpp-euler-sum-lt` | def | definition | definition-construction | 0 |
| 7 | 10 | `gpp-hadamard-shadow-pair-algebra-reflection-invariant` | def | definition | definition-construction | 0 |
| 8 | 9 | `gpp-bsd-point-count` | def | definition | definition-construction | 0 |
| 9 | 9 | `gpp-euler-sum-dg` | def | definition | definition-construction | 0 |
| 10 | 9 | `gpp-ramanujan-hn` | def | definition | definition-construction | 0 |
| 11 | 7 | `gpp-mestre-rank-kernel-trace-of-frobenius` | def | definition | definition-construction | 0 |
| 12 | 7 | `gpp-ramanujan-cpow-af` | def | definition | definition-construction | 0 |
| 13 | 7 | `gpp-ramanujan-f-af` | def | definition | definition-construction | 0 |
| 14 | 7 | `gpp-shadow-euler-shadow-coupling` | def | definition | definition-construction | 1 |
| 15 | 7 | `gpp-shadow-euler-shadow-product-formula` | def | definition | definition-construction | 2 |
| 16 | 6 | `gpp-euler-sum-gt` | def | definition | definition-construction | 0 |
| 17 | 6 | `gpp-perfect-e8-sigma-k` | def | definition | definition-construction | 0 |
| 18 | 6 | `gpp-shadow-euler-finite-core-glueball-s` | def | definition | definition-construction | 0 |
| 19 | 5 | `gpp-golden-hyperbolic-discr-a` | def | definition | definition-construction | 0 |
| 20 | 5 | `gpp-golden-hyperbolic-finite-place-kernel` | def | definition | definition-construction | 1 |

### Upstream

| Rank by dependents | Dependents | Slug | Kind | Status | Provenance | Citations |
|---:|---:|---|---|---|---|---:|
| 1 | 146 | `complex-is-positive-definite-star` | theorem | proved | gpp-formalization-known | 0 |
| 3 | 49 | `rat-finite-adele-ring-nat-mul-integral` | def | definition | definition-construction | 0 |
| 4 | 44 | `rat-finite-adele-ring-integral-adeles` | def | definition | definition-construction | 0 |
| 5 | 41 | `complex-is-positive-definite-integral-nonneg` | theorem | proved | gpp-formalization-known | 0 |
| 6 | 35 | `rat-finite-adele-ring-haar` | def | definition | definition-construction | 0 |
| 8 | 26 | `rat-finite-adele-ring-integral-div-nat` | def | definition | definition-construction | 0 |
| 9 | 23 | `complex-is-positive-definite` | def | definition | definition-construction | 0 |
| 10 | 22 | `complex-has-order-le-mono` | theorem | proved | gpp-formalization-known | 0 |
| 11 | 20 | `complex-digamma-gauss-log-pot` | def | definition | definition-construction | 0 |
| 12 | 18 | `strongly-continuous-unitary-group-domain` | def | definition | definition-construction | 0 |
| 13 | 14 | `complex-weierstrass-factor` | def | definition | definition-construction | 0 |
| 14 | 13 | `complex-rect-int` | def | definition | definition-construction | 0 |
| 15 | 12 | `rat-finite-adele-ring-nat-mul-integral-add-subgroup` | def | definition | definition-construction | 0 |
| 16 | 11 | `complex-edge-int` | def | definition | definition-construction | 0 |
| 17 | 10 | `complex-has-order-le` | def | definition | definition-construction | 0 |
| 18 | 10 | `matrix-col-sel` | def | definition | definition-construction | 0 |
| 19 | 9 | `complex-digamma-gauss-inv-quad` | def | definition | definition-construction | 0 |
| 20 | 9 | `complex-digamma-vertical-re-term` | def | definition | definition-construction | 0 |
| 21 | 9 | `real-log-one-sub-partial-sum` | def | definition | definition-construction | 0 |
| 22 | 9 | `strongly-continuous-unitary-group-has-deriv-at-d-u` | theorem | proved | gpp-formalization-known | 0 |

### QuantumGravity

| Rank by dependents | Dependents | Slug | Kind | Status | Provenance | Citations |
|---:|---:|---|---|---|---|---:|
| 1 | 172 | `gpp-equator-thermal-h-f` | def | definition | definition-construction | 0 |
| 2 | 39 | `gpp-digamma-digamma` | def | definition | definition-construction | 1 |
| 3 | 33 | `gpp-spectral-rho-rho-gamma` | def | definition | definition-construction | 0 |
| 4 | 22 | `gpp-spectral-rho-rho-step-factor` | def | definition | definition-construction | 0 |
| 5 | 15 | `gpp-spectral-rho-continuous-step-continuous-step-factor` | def | definition | definition-construction | 0 |
| 6 | 13 | `gpp-gamma-wiener-hopf-hminus` | def | definition | definition-construction | 0 |
| 7 | 13 | `gpp-gamma-wiener-hopf-hplus` | def | definition | definition-construction | 0 |
| 9 | 11 | `gpp-spectral-rho-chamber-chamber-poly` | def | definition | definition-construction | 0 |
| 10 | 9 | `gpp-all-loop-finiteness-pe` | def | definition | definition-construction | 0 |
| 11 | 9 | `gpp-eisenstein-eisenstein-coeff` | def | definition | definition-construction | 0 |
| 12 | 8 | `gpp-logistic-fourier-pair-logistic` | def | definition | definition-construction | 0 |
| 13 | 7 | `gpp-sinh-weierstrass-tendsto-prod-one-add-sq-div` | theorem | proved | gpp-formalization-known | 0 |
| 14 | 6 | `gpp-gamma-modulus-gamma-one-add-mul-gamma-one-sub` | theorem | proved | gpp-formalization-known | 0 |
| 15 | 6 | `gpp-spectral-gamma-pair-gamma-pair` | def | definition | definition-construction | 0 |
| 16 | 6 | `gpp-spectral-rho-rho-gamma-succ-step-factor` | theorem | proved | unclassified-audit-pending | 0 |
| 17 | 5 | `gpp-finite-weighted-covariance-symmetrization-covariance-numerator` | def | definition | definition-construction | 0 |
| 18 | 5 | `gpp-finite-weighted-covariance-symmetrization-total-weight` | def | definition | definition-construction | 0 |
| 19 | 5 | `gpp-local-shadow-arch-kernel` | def | definition | definition-construction | 0 |
| 20 | 5 | `gpp-planck-form-n-b` | def | definition | definition-construction | 0 |
| 21 | 5 | `gpp-spectral-rho-chamber-chamber-coeff` | def | definition | definition-construction | 0 |

### NoGo

| Rank by dependents | Dependents | Slug | Kind | Status | Provenance | Citations |
|---:|---:|---|---|---|---|---:|
| 1 | 81 | `gpp-no-go-finite-loewner-no-masking-lp` | def | definition | definition-construction | 0 |
| 2 | 13 | `gpp-boundary-u2-omega` | def | definition | definition-construction | 0 |
| 5 | 8 | `gpp-no-go-finite-no-masking-dp` | def | definition | definition-construction | 0 |
| 6 | 8 | `gpp-no-go-finite-no-masking-f-pair` | def | definition | definition-construction | 0 |
| 7 | 7 | `gpp-no-go-finite-no-masking-ep` | def | definition | definition-construction | 0 |
| 8 | 7 | `gpp-no-go-finite-no-masking-multi-phi-r` | def | definition | definition-construction | 0 |
| 9 | 7 | `gpp-no-go-quartet-three-node-d-pos` | theorem | proved | unclassified-audit-pending | 0 |
| 10 | 6 | `gpp-no-go-finite-loewner-no-masking-loewner-k` | def | definition | definition-construction | 0 |
| 11 | 5 | `gpp-boundary-u2-prod4` | def | definition | definition-construction | 0 |
| 12 | 5 | `gpp-no-go-laguerre-cutoff-lag` | def | definition | definition-construction | 0 |
| 13 | 4 | `gpp-boundary-u2-alt4` | def | definition | definition-construction | 0 |
| 14 | 4 | `gpp-boundary-u2-theta0` | def | definition | definition-construction | 0 |
| 15 | 4 | `gpp-no-go-finite-no-masking-e-pos` | lemma | proved | unclassified-audit-pending | 0 |
| 16 | 4 | `gpp-no-go-finite-no-masking-multi-apoly-r` | def | definition | definition-construction | 0 |
| 18 | 3 | `gpp-hudson-laguerre-hardy-hardy-leakage` | def | definition | definition-construction | 0 |
| 19 | 3 | `gpp-no-go-confluent-stieltjes-gram-jet-gram` | def | definition | definition-construction | 0 |
| 20 | 3 | `gpp-no-go-finite-no-masking-bpoly` | def | definition | definition-construction | 0 |
| 21 | 3 | `gpp-no-go-finite-no-masking-ktot` | def | definition | definition-construction | 0 |
| 22 | 3 | `gpp-no-go-finite-no-masking-multi-bpoly-r` | def | definition | definition-construction | 0 |
| 23 | 3 | `gpp-no-go-finite-no-masking-multi-ktot-r` | def | definition | definition-construction | 0 |
