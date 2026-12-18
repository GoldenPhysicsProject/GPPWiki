# GPPWiki round 2 — CelestialHolography prose report

The batch was written to `~/workspace/gppwiki-round2/prose/celestial.json` at the pinned commit 29eb87b7, and it contains 73 records in total. The batch consists of 70 generated CelestialHolography declaration entries written as new draft prose and the 3 pre-existing CelestialHolography draft entries after audit, and every record carries entry_state draft. No GitHub push was made, and no existing gppwiki-build script was executed.

## Selection method and counts

The 70 new entries are the generated CelestialHolography declarations with the highest dependent counts, with slugs already prose-complete in `~/workspace/gppwiki-build/entries/prose/*.json` skipped and with the trivial structure accessor `gpp-grassmannian-googly-decomposition-p6-ext` skipped despite its 632 dependents. Ties in dependent count were broken by ascending slug so that the selection is deterministic. The selected dependent counts run from 131 down to 14, and the cutoff falls inside a tie at 14 dependents, where 9 generated declarations share the count and the first 2 in slug order are included. The 7 tied declarations excluded by the cutoff are `gpp-einstein-chiral-curvature-blocks-reverse-riemann-hodge-orientation`, `gpp-klein-spinor-incidence-dirac-twistor`, `gpp-lorentz-null-cone-orientation-real-spinor4`, `gpp-raised-box-concrete-moment-inner-simplex-strip`, `gpp-rank-two-projective-system-point`, `gpp-split-signature-light-parity-split-label` and `gpp-twistor-representation-convention-dual-twistor-physical-weight`, and they are the natural head of the next CelestialHolography batch.

All 70 new entries are definitions in the extracted data, comprising 47 def declarations, 15 abbrev declarations and 8 structure declarations across 43 modules, and 23 of the 70 have no recorded docstring. The extracted statement for a definition, abbreviation or structure displays its signature without its body or fields, so the prose for these entries claims only what the signature, the docstring where one is recorded, and the recorded dependents and sibling declarations support. Where a property such as preservation, involutivity or a fixed-point characterization is mentioned, the prose attributes it to the companion statement that records it rather than to the definition itself, and each provenance note states this basis.

## Provenance labels and citations

The provenance label counts are 70 records labelled definition-construction and 3 records labelled gpp-formalization-known, and no novelty claim is made for any record in the batch. The definition-construction label follows the extracted definition status of each of the 70 new entries, and the gpp-formalization-known label on the 3 audited drafts was recorded by the earlier prose batch celestial-sm-ym-string and was retained conservatively. The batch contains exactly 1 citation, on `gpp-klein-gordon-pairing-kg-pairing`, where the declaration docstring cites equation (3.6) of arXiv:1705.01027 and the citation fields for S. Pasterski and S.-H. Shao, Conformal basis for flat space amplitudes, 2017, are taken from the existing prose-complete record for that source, with relation formalized-from and with doi and url left null. Every other record has an empty citation list, because no citation is recorded for it in the extracted data and no citation was invented to fill the gap.

## Draft audit outcomes

The draft `gpp-arithmetic-tempered-principal-series-centered-tempered-iff-principal` was confirmed in substance and expanded. Its original explanation stated the equivalence exactly, and the audited record names the predicate CenteredTempered ρ, states that the equivalence carries no further hypothesis on ρ, and retains the boundary that a conclusion about another spectral quantity requires the separate bridge relating that quantity to ρ.

The draft `gpp-mellin-power-law-classification` was corrected. Its original explanation wrote the power law with an undefined variable ω and omitted the hypotheses, and the audited record names all three hypotheses of positivity on positive inputs, multiplicativity on positive inputs and continuity on (0, ∞), writes the conclusion as φ(x) = x^α for every positive x, and states that the unique real exponent α is unrestricted in sign.

The draft `gpp-mellin-scale-shadow-norm-sq` was corrected and qualified. Its original explanation spoke of preserved squared L² mass, which suggests a square-integrability hypothesis that the statement does not carry, and the audited record states the equality of the two squared integrals over (0, ∞) for every real function f with no measurability or integrability hypothesis, with the coordinate form x ↦ x⁻¹·f(x⁻¹) taken from the docstring.

## Self-audit

Each record was checked against its extracted statement, docstring, dependent list and sibling declarations before inclusion. The output was validated mechanically for exactly the seven required fields per record, for entry_state draft on all 73 records, for provenance labels and citation relations inside the permitted enumerations, for non-empty aliases, and for complete-sentence explanation, why_it_matters and provenance_note fields, and no explanation or why_it_matters text is duplicated between records. The batch contains no conditional phrasing of s = Δ and no claim beyond the exact statement of any declaration.

## Records

| # | Slug | Dependents | Kind | Provenance label | Citations |
| --- | --- | ---: | --- | --- | ---: |
| 1 | `gpp-grassmannian-googly-decomposition-p6` | 131 | structure | definition-construction | 0 |
| 2 | `gpp-flat-infinity-celestial-factorization-spinor2` | 72 | abbrev | definition-construction | 0 |
| 3 | `gpp-einstein-null-ray-sl2-geometry-ray-state` | 61 | abbrev | definition-construction | 0 |
| 4 | `gpp-klein-spinor-incidence-c-minus` | 57 | def | definition-construction | 0 |
| 5 | `gpp-ambidextrous-penrose-ray-quotients-sturm-state` | 56 | abbrev | definition-construction | 0 |
| 6 | `gpp-klein-spinor-incidence-c-plus` | 56 | def | definition-construction | 0 |
| 7 | `gpp-klein-spinor-incidence-scale4` | 54 | def | definition-construction | 0 |
| 8 | `gpp-raised-box-concrete-moment-integrand` | 52 | def | definition-construction | 0 |
| 9 | `gpp-ambitwistor-contact-neutral-cone-contact-vector` | 45 | abbrev | definition-construction | 0 |
| 10 | `gpp-grassmannian-googly-decomposition-klein-q` | 45 | def | definition-construction | 0 |
| 11 | `gpp-conformal-primary-wavefunction-spacetime` | 39 | abbrev | definition-construction | 0 |
| 12 | `gpp-einstein-null-ray-sl2-geometry-act2` | 37 | def | definition-construction | 0 |
| 13 | `gpp-regulated-box-dilog-series-li2-series` | 36 | def | definition-construction | 0 |
| 14 | `gpp-grassmannian-googly-decomposition-chart-plucker` | 35 | def | definition-construction | 0 |
| 15 | `gpp-einstein-chiral-curvature-blocks-curvature-blocks` | 32 | structure | definition-construction | 0 |
| 16 | `gpp-twistor-annihilator-incidence-pair4` | 32 | def | definition-construction | 0 |
| 17 | `gpp-flat-infinity-celestial-factorization-null-momentum` | 29 | def | definition-construction | 0 |
| 18 | `gpp-penrose-local-twistor-einstein-quotient-einstein-ray-state` | 29 | abbrev | definition-construction | 0 |
| 19 | `gpp-tagged-ambitwistor-parity-dual-twistor` | 29 | structure | definition-construction | 0 |
| 20 | `gpp-tagged-ambitwistor-parity-twistor` | 29 | structure | definition-construction | 0 |
| 21 | `gpp-lorentz-hermitian-discrete-geometry-r4` | 28 | abbrev | definition-construction | 0 |
| 22 | `gpp-spin-product-center-time-orientation-vector-center-character` | 28 | def | definition-construction | 0 |
| 23 | `gpp-klein-null-infinity-boundary-infinity-point` | 27 | def | definition-construction | 0 |
| 24 | `gpp-twistor-weight-duality-fourier-weight` | 27 | def | definition-construction | 0 |
| 25 | `gpp-continuous-sech-levy-kernel-levy-density` | 26 | def | definition-construction | 0 |
| 26 | `gpp-positive-real-complex-conj` | 26 | def | definition-construction | 0 |
| 27 | `gpp-spin-center-exchange-z4-lift-spin-pair` | 25 | abbrev | definition-construction | 0 |
| 28 | `gpp-ambitwistor-contact-neutral-cone-contact-half` | 24 | abbrev | definition-construction | 0 |
| 29 | `gpp-celestial-light-weyl-intertwiners-weight-pair` | 24 | abbrev | definition-construction | 0 |
| 30 | `gpp-contact-clifford-weyl-bridge-exchange-matrix` | 24 | def | definition-construction | 0 |
| 31 | `gpp-ambidextrous-penrose-ray-quotients-sturm-generator` | 22 | def | definition-construction | 0 |
| 32 | `gpp-grassmannian-gr24-ambient` | 22 | abbrev | definition-construction | 0 |
| 33 | `gpp-pss-momentum-rad` | 22 | def | definition-construction | 0 |
| 34 | `gpp-tagged-ambitwistor-parity-ambitwistor` | 22 | structure | definition-construction | 0 |
| 35 | `gpp-twistor-weight-duality-twistor-weight` | 21 | def | definition-construction | 0 |
| 36 | `gpp-polarization-selector-no-go-sky-plane` | 20 | abbrev | definition-construction | 0 |
| 37 | `gpp-spin-product-center-time-orientation-center-scale` | 20 | def | definition-construction | 0 |
| 38 | `gpp-ambient-four-duality-spine-epsilon-pair` | 19 | def | definition-construction | 0 |
| 39 | `gpp-einstein-null-ray-sl2-geometry-ray-weyl` | 19 | def | definition-construction | 0 |
| 40 | `gpp-lorentzian-twistor-polarity-c4` | 19 | abbrev | definition-construction | 0 |
| 41 | `gpp-penrose-local-twistor-einstein-quotient-ray-local-twistor` | 19 | structure | definition-construction | 0 |
| 42 | `gpp-wiener-hopf-weight-extension-extended-wiener-hopf-weight` | 19 | def | definition-construction | 0 |
| 43 | `gpp-ambitwistor-sturm-bidegrees-bi-weight` | 18 | abbrev | definition-construction | 0 |
| 44 | `gpp-klein-gordon-pairing-kg-pairing` | 18 | def | definition-construction | 1 |
| 45 | `gpp-shadow-sign-opposition-p1` | 18 | def | definition-construction | 0 |
| 46 | `gpp-ambidextrous-penrose-ray-quotients-scale-sturm-state` | 17 | def | definition-construction | 0 |
| 47 | `gpp-continuous-sech-levy-kernel-compensated-levy-kernel` | 17 | def | definition-construction | 0 |
| 48 | `gpp-flat-infinity-celestial-factorization-scale-m2` | 17 | def | definition-construction | 0 |
| 49 | `gpp-positive-real-critical-reflection` | 17 | def | definition-construction | 0 |
| 50 | `gpp-pss-momentum-kmap` | 17 | def | definition-construction | 0 |
| 51 | `gpp-shadow-sign-opposition-p2` | 17 | def | definition-construction | 0 |
| 52 | `gpp-split-signature-hodge-grassmannian-split-star` | 17 | def | definition-construction | 0 |
| 53 | `gpp-tagged-ambitwistor-parity-exchange` | 17 | def | definition-construction | 0 |
| 54 | `gpp-twistor-canonical-shift-canonical-degree` | 17 | def | definition-construction | 0 |
| 55 | `gpp-ambitwistor-contact-neutral-cone-half-pair` | 16 | def | definition-construction | 0 |
| 56 | `gpp-einstein-infinity-twistor-family-infinity-twistor` | 16 | def | definition-construction | 0 |
| 57 | `gpp-googly-antiunitary-exchange-googly-exchange` | 16 | def | definition-construction | 0 |
| 58 | `gpp-penrose-twistor-incidence-quotient-spinor2-c` | 16 | abbrev | definition-construction | 0 |
| 59 | `gpp-pss-radial-pairing-wave-packet` | 16 | def | definition-construction | 0 |
| 60 | `gpp-raised-box-concrete-moment-simplex-moment` | 16 | def | definition-construction | 0 |
| 61 | `gpp-split-signature-googly-factorization-lr-label` | 16 | structure | definition-construction | 0 |
| 62 | `gpp-twistor-canonical-shift-serre-weight` | 16 | def | definition-construction | 0 |
| 63 | `gpp-weyl-quartic-null-reconstruction-weyl-pair` | 16 | structure | definition-construction | 0 |
| 64 | `gpp-flat-sky-jacobi-curve-sky-state--7ba2ef` | 15 | def | definition-construction | 0 |
| 65 | `gpp-legendre-crossing-sturm-connection-legendre-potential` | 15 | def | definition-construction | 0 |
| 66 | `gpp-massive-cut-physical-coordinates-beta-coord` | 15 | def | definition-construction | 0 |
| 67 | `gpp-split-signature-hodge-grassmannian-split-complement` | 15 | def | definition-construction | 0 |
| 68 | `gpp-twistor-canonical-shift-projective-twistor-dim` | 15 | def | definition-construction | 0 |
| 69 | `gpp-ambitwistor-contact-neutral-cone-exchange-halves` | 14 | def | definition-construction | 0 |
| 70 | `gpp-continuous-sech-levy-frequency-derivative-frequency-derivative-kernel` | 14 | def | definition-construction | 0 |
| 71 | `gpp-arithmetic-tempered-principal-series-centered-tempered-iff-principal` | 1 | theorem (audited draft) | gpp-formalization-known | 0 |
| 72 | `gpp-mellin-power-law-classification` | 0 | theorem (audited draft) | gpp-formalization-known | 0 |
| 73 | `gpp-mellin-scale-shadow-norm-sq` | 0 | theorem (audited draft) | gpp-formalization-known | 0 |
