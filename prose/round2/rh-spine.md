# GPPWiki round 2 prose report: lane RH-SPINE

## Selection rule

The batch was selected from `~/workspace/gppwiki-build/entries/data/entries.json` at the pinned GPPVerify revision `29eb87b7` by taking entries whose topic is `RiemannHypothesis` and whose entry state is `generated`, excluding every slug already marked `prose-complete` in `~/workspace/gppwiki-build/entries/prose/*.json`, ordering the remainder by dependents count descending with slug as the tie-break, and then walking that order while skipping declarations that cannot be explained exactly from the statement and docstring fields. The walk stopped when 70 entries had been accepted. The accepted entries run from 1684 dependents down to 22 dependents, and 37 higher-ranked declarations were skipped for the exactness reasons listed below. No existing script in `gppwiki-build` was executed, and the data files were read as JSON only.

## Self-audit

Every explanation was self-audited against its exact Lean statement and docstring before the output was written. The audit checked the parameters and hypotheses in each signature, including signatures that carry no positivity, primality, regularity, or involutivity hypothesis where a reader might expect one, and the prose names the absence of such a hypothesis wherever it affects the reading. The audit also checked that no definition is described as proving a property that the entry does not state, that named hypotheses and premises are described as named rather than asserted, that the boundary-triplet datum is described as specification data that is not constructed in the tree, and that no entry phrases $s = \Delta$ as conditional. A mechanical check then verified that the output contains exactly 70 entries, that every slug is a generated RiemannHypothesis entry that was not already prose-complete, that the slugs appear in dependents-descending order, that every entry carries exactly the required fields with entry state `draft`, that every provenance label belongs to the permitted enumeration, that every citation carries exactly the required structured fields with a permitted relation, and that all 70 explanations and all 70 why-it-matters texts are distinct and end in complete sentences.

## Provenance label counts

- `conjecture-open`: 2
- `definition-construction`: 64
- `unclassified-audit-pending`: 4

No entry in this batch is labelled `gpp-native-novel`, because no entry record in the batch supports a novelty claim. The four proved theorems are labelled `unclassified-audit-pending` because their records carry no external citation that would support a stronger label, and the two named hypothesis or premise propositions are labelled `conjecture-open` because their docstrings record that they are named rather than asserted.

## Citations added

A total of 6 citations were added, and every one of them records a blueprint reference taken from the entry `blueprint_refs` field. No citation was invented, and no bibliographic detail beyond the blueprint label and location is asserted, because the entry records contain no further bibliographic information for these references. The remaining 64 entries carry an empty citation list because their records contain no citation and no blueprint reference.

- `gpp-haar-positivity-weil-positive-type`: Blueprint reference thm:prime-hankel-all-order-strict (blueprint/src/web.tex, line 2756), relation `blueprint`.
- `gpp-weil-ladder-has-support-in`: Blueprint reference thm:gns-positive-type (blueprint/src/web.tex, line 2880), relation `blueprint`.
- `gpp-arithmetic-reflection-arithmetic-reflection-positivity`: Blueprint reference sec:hidden-zeros (blueprint/src/web.tex, line 9167), relation `blueprint`.
- `gpp-log-deriv-zero-free-xi`: Blueprint reference thm:gns-positive-type (blueprint/src/web.tex, line 5362), relation `blueprint`.
- `gpp-su11-prime-poisson`: Blueprint reference thm:gns-positive-type (blueprint/src/web.tex, line 3970), relation `blueprint`.
- `gpp-prime-hellinger-threshold-two-le`: Blueprint reference thm:gns-positive-type (blueprint/src/web.tex, line 6530), relation `blueprint`.

## Accepted slugs

The accepted slugs are listed in selection order, with the dependents count that determined the order.

1. `gpp-sparse-chowla-s` (1684 dependents, def, definition)
2. `lower-bound-log-series-z` (1079 dependents, def, definition)
3. `gpp-mobius-koszul-d` (863 dependents, def, definition)
4. `gpp-window-bilinear-hw` (363 dependents, def, definition)
5. `gpp-meyer-spectral-weil-is-test-function` (252 dependents, def, definition)
6. `gpp-ccm-translation-dirichlet-alpha` (226 dependents, def, definition)
7. `gpp-archimedean-id-hline` (194 dependents, def, definition)
8. `gpp-idele-q-af` (167 dependents, abbrev, definition)
9. `gpp-meyer-spectral-weil-spectral-transform` (152 dependents, def, definition)
10. `global-tate-poisson-aq` (111 dependents, abbrev, definition)
11. `gpp-weil-criterion-nontrivial-zeros` (92 dependents, def, definition)
12. `cd` (85 dependents, structure, definition)
13. `gpp-zero-hilbert-zero` (83 dependents, abbrev, definition)
14. `gpp-bt-sigma-bt-sigma-datum` (76 dependents, structure, definition)
15. `gpp-packet-pairing-rho-bar` (74 dependents, def, definition)
16. `gpp-heart-reduction-hfun` (72 dependents, def, definition)
17. `gpp-smith-hfin` (66 dependents, def, definition)
18. `gpp-xi-zero-counting-zero-mult` (63 dependents, def, definition)
19. `gpp-idele-q-idele` (58 dependents, abbrev, definition)
20. `gpp-pin-celestial-window-core` (49 dependents, def, definition)
21. `gpp-suzuki-kick-cone-a0` (49 dependents, def, definition)
22. `gpp-haar-positivity-weil-positive-type` (48 dependents, def, definition)
23. `gpp-smith-dvd-idx` (47 dependents, structure, definition)
24. `gpp-zero-hilbert-on-line` (47 dependents, def, definition)
25. `gpp-mertens-mellin-abel` (46 dependents, theorem, proved)
26. `global-tate-poisson-principal` (44 dependents, def, definition)
27. `gpp-bt-sigma-c1-half-weight` (43 dependents, def, definition)
28. `gpp-archimedean-floor-archimedean-term` (42 dependents, def, definition)
29. `gpp-global-von-mangoldt-von-mangoldt-complex` (42 dependents, def, definition)
30. `gpp-weil-ladder-has-support-in` (42 dependents, def, definition)
31. `gpp-weil-criterion-zeta-involution` (38 dependents, def, definition)
32. `gpp-bt-sigma-w-pos-theta-h8` (37 dependents, def, definition)
33. `gpp-ivl-ivl` (37 dependents, structure, definition)
34. `gpp-arithmetic-reflection-arithmetic-reflection-positivity` (35 dependents, def, definition)
35. `gpp-bt-sigma-unit-stratum-term` (34 dependents, def, definition)
36. `gpp-heart-reduction-xi-e` (34 dependents, def, definition)
37. `gpp-weil-ladder-prime-side` (34 dependents, def, definition)
38. `global-tate-poisson-pure-tensor` (33 dependents, def, definition)
39. `gpp-hlow-hlow` (33 dependents, theorem, proved)
40. `rh-wave-lean-moment-lap` (33 dependents, def, definition)
41. `gpp-archimedean-frequency-split-zq` (32 dependents, def, definition)
42. `gpp-quartic-gauss-five-zeta` (32 dependents, def, definition)
43. `gpp-weil-criterion-paired-form` (32 dependents, def, definition)
44. `gpp-heart-laplace-dfun` (30 dependents, def, definition)
45. `gpp-box-curvature-gcl` (29 dependents, def, definition)
46. `gpp-heart-laplace-c1` (29 dependents, def, definition)
47. `gpp-ivl-mem` (29 dependents, def, definition)
48. `global-tate-poisson-int-box` (28 dependents, def, definition)
49. `gpp-archimedean-id-hline-continuous` (28 dependents, theorem, proved)
50. `gpp-bt-sigma-local-euler-stratum-sn` (28 dependents, def, definition)
51. `gpp-hlow-test-domain` (28 dependents, def, definition)
52. `gpp-time-band-iset` (28 dependents, def, definition)
53. `global-tate-poisson-adelic-fourier` (27 dependents, def, definition)
54. `gpp-archimedean-floor-archimedean-floor--a78268` (27 dependents, def, definition)
55. `gpp-window-crossing-bump-profile` (27 dependents, def, definition)
56. `gpp-window-crossing-flint-bump` (27 dependents, def, definition)
57. `global-tate-poisson-adelic-schwartz` (26 dependents, def, definition)
58. `gpp-idele-q-pr` (26 dependents, abbrev, definition)
59. `gpp-shift-presentation-b-nform` (26 dependents, def, definition)
60. `gpp-smith-smith-dil--f3e657` (26 dependents, def, definition)
61. `global-tate-poisson-int-indicator` (25 dependents, def, definition)
62. `gpp-bt-sigma-block-form` (25 dependents, def, definition)
63. `gpp-log-deriv-zero-free-xi` (25 dependents, def, definition)
64. `gpp-su11-prime-poisson` (25 dependents, def, definition)
65. `gpp-idele-q-lnorm` (24 dependents, def, definition)
66. `gpp-plastic-curv` (24 dependents, def, definition)
67. `gpp-prime-hellinger-threshold-two-le` (23 dependents, theorem, proved)
68. `gpp-smith-hinf-r` (23 dependents, abbrev, definition)
69. `gpp-smith-j2` (23 dependents, def, definition)
70. `global-tate-poisson-coset-indicator` (22 dependents, def, definition)

## Rejected as not exactly explainable

The following declarations ranked at or above the cutoff by dependents count and were skipped because a specific explanation cannot be written exactly from the statement and docstring fields in the data. The reason for each rejection is stated in full, and no prose was written for any of these slugs in this batch.

- `gpp-twistor-confluent-hankel-fake-h1` (1725 dependents): No docstring and the rational value is not present in the statement field, so no specific explanation can be written exactly.
- `gpp-log-partition-variance-m` (1124 dependents): The docstring formula $m = F'/F$ does not identify $F$ in terms of the signature parameters $a$, $\varphi$, $q$, and $x$, so the mean cannot be stated exactly from the entry fields.
- `gpp-twistor-confluent-hankel-fake-h3` (486 dependents): No docstring and the rational value is not present in the statement field, so no specific explanation can be written exactly.
- `gpp-octonion-e2` (255 dependents): No docstring, and the basis element is an accessor-style constant whose coordinates are not present in the statement field.
- `gpp-twistor-confluent-hankel-fake-h4` (217 dependents): No docstring and the rational value is not present in the statement field, so no specific explanation can be written exactly.
- `gpp-sedenion-hi` (167 dependents): The docstring gives the basis-element formula $e_{8+i}$ while the signature takes a general octonion, so the action on a general input cannot be stated exactly from the entry fields.
- `gpp-causal-kernels-hh` (154 dependents): The docstring formula $h = w - cZ$ does not identify the functions $w$ and $Z$ in terms of the signature parameters $c$ and $t$.
- `gpp-spread-average-h-k` (111 dependents): The docstring formula involves a convolution with an unidentified function $D$, so the resulting function cannot be stated exactly from the entry fields.
- `gpp-window-minorant-l036-piece-q` (107 dependents): The docstring names a coefficient list for piece $i$ without recording its contents or the rule that produces it.
- `gpp-prime-occupation-tail-succ` (103 dependents): The docstring formula $1 - p^{-\beta}$ does not identify the prime $p$ in terms of the signature index $i$, so the success probability cannot be attached to its index exactly.
- `gpp-window-b-piece-check-piece-of` (102 dependents): The docstring names a kernel-checked Boolean condition without stating the condition that is checked.
- `gpp-twistor-confluent-hankel-fake-h5` (78 dependents): No docstring and the rational value is not present in the statement field, so no specific explanation can be written exactly.
- `gpp-number-gibbs-two-parameter-strict-number-log-energy` (70 dependents): The docstring is a label only and records no formula for the logarithmic observable as a function of $n$.
- `gpp-zeta-gibbs-summability-log-energy` (64 dependents): The docstring is a label only and records no formula for the arithmetic log-energy as a function of $n$.
- `gpp-arithmetic-split-coordinates-sigma` (58 dependents): The docstring describes a real displacement from the center $\operatorname{Re} s = 1/2$ without recording the signed formula, so the displacement cannot be stated exactly.
- `gpp-number-gibbs-two-parameter-strict-number-gibbs-weight` (57 dependents): The docstring names an unnormalized two-parameter weight without recording its formula or the separate roles of $\beta$ and $\eta$.
- `gpp-gwef-c1-chi` (55 dependents): No docstring, and the complex-valued function is not identified by the statement field.
- `gpp-zeta-gibbs-fisher-log-energy-variance` (41 dependents): The docstring names a quotient-form variance without recording the quotient, so the quantity cannot be stated exactly.
- `gpp-number-gibbs-quadratic-normalized-moments-probability` (37 dependents): The docstring names a normalized probability mass without recording its formula or the separate roles of $\beta$ and $\eta$.
- `gpp-octonion-e4` (36 dependents): No docstring, and the basis element is an accessor-style constant whose coordinates are not present in the statement field.
- `gpp-riemann-phi-f1` (36 dependents): The docstring records only $f'$, without identifying the function $f$ whose derivative is taken.
- `gpp-scale-mass-dilation-character` (33 dependents): The docstring is a label only and records no formula for the half-density-normalized dilation character in terms of $s$ and $a$.
- `gpp-window-block-data-l036-mu-row-ok` (33 dependents): No docstring, and the Boolean row check is not stated in the statement field.
- `gpp-window-block-data-l036-res-row-ok` (33 dependents): No docstring, and the Boolean row check is not stated in the statement field.
- `gpp-window-block-data-l036-w-row-ok` (33 dependents): No docstring, and the Boolean row check is not stated in the statement field.
- `gpp-riemann-phi-f2` (31 dependents): The docstring records only $f''$, without identifying the function $f$ whose second derivative is taken.
- `gpp-weil-hilbert-weil-bil-fun` (31 dependents): The docstring names a symmetrised polarization without recording the polarization formula or the exact Weil form being polarized.
- `gpp-countable-fisher-moment-limit-infinite-moment` (29 dependents): The docstring is a label only and records no formula for the countable raw moment in terms of $w$, $x$, and $r$.
- `gpp-finite-fisher-moment-bridge-fisher-numerator` (29 dependents): The docstring describes a division-free covariance determinant numerator and its reduction at $m_0 = 1$ without recording the polynomial in $m_0$ through $m_4$, so the quantity cannot be stated exactly.
- `gpp-completed-resolvent-sector-d1` (27 dependents): The docstring says only that the function is a first derivative, without identifying the function being differentiated or the variable of differentiation.
- `global-tate-poisson-idele-to-adele` (26 dependents): The docstring is a label only for the embedding of an idèle as an adele, and the component formula is not present in the statement field.
- `gpp-completed-resolvent-sector-d2` (26 dependents): The docstring says only that the function is a second derivative, without identifying the function being differentiated or the variable of differentiation.
- `gpp-finite-model-space-reflection-no-go-state` (26 dependents): No docstring, and the abbreviated state type is not identified by the statement field.
- `gpp-window-ball-bq` (24 dependents): The abbreviation body is not present in the statement field, and the docstring label does not identify the centre and radius components exactly.
- `gpp-window-block-l036-lr` (24 dependents): The abbreviation body is not present in the statement field, so the numerical value of the window half-width cannot be stated exactly.
- `gpp-cramer-intensity-bound-rate` (23 dependents): The docstring names a Cramér rate without recording its formula in terms of the intensity $\alpha$ and the mean $w$.
- `gpp-krein-bridge-kform` (23 dependents): The docstring names the Toeplitz form of a kernel without recording the quadratic-form formula, including its sign and index convention.

## Output

The prose output is `~/workspace/gppwiki-round2/prose/rh-spine.json`, mapping each accepted slug to its explanation, why-it-matters text, entry state `draft`, aliases, citations, provenance label, and provenance note. This report is `~/workspace/gppwiki-round2/reports/rh-spine.md`. Nothing was pushed to GitHub, and integration is left to the coordinator.
