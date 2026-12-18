# Audit — prose batches 1 and 2

Pinned source: GPPVerify `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Every statement record in both batches was read and checked against its quoted statement. Source files were spot-fetched through the GitHub API at the pin for every record whose quoted statement was incomplete or whose explanation expanded a defined proposition, and the explanations for those records were checked against the fetched definitions. No article was rewritten. Only files under `prose/` were touched.

## Criteria

A record is prose-complete only when all of the following hold. The explanation matches the quoted statement exactly, with the hypotheses named and with no stronger claim than the statement makes. The explanation states what the result is and the significance field states what it does, in plain full sentences with no word fluff, no half sentences, and no clipped telegram fragments. The provenance label is supported by the record, and a novelty claim is conservative. Every citation is real in shape, with no invented arXiv identifier, DOI, or year, and every unknown field is labelled unknown. The prose is timeless, clear, and professional, with no slogans, filler, or hype. The identity s = Δ is never stated as conditional. No mass and no mass gap is claimed as derived.

One rule was applied consistently to citations. An unknown field labelled unknown is acceptable where no external claim depends on it, as with elementary chart algebra, defined-object identities, and the GPP programme paper cited with its version. Where the provenance label asserts a known or classical external result, a real external citation must support that label. A placeholder citation, a context-only citation, or a GPP manuscript alone does not support such a label, and those records are draft until the source is cited or the label is lowered.

## Verdict counts

| Batch | Records audited | Prose-complete | Draft |
|---|---:|---:|---:|
| Batch 1, `rh/` (7 concepts, 20 modules) | 47 | 42 | 5 |
| Batch 2, `celestial-sm-ym-string/` (14 concepts, 33 modules) | 64 | 32 | 32 |
| Total | 111 | 74 | 37 |

The batch 2 prose-complete count is a prose verdict. It is conditional on the mechanical schema normalization described under article-level and batch-level flags, because batch 2 records do not yet carry the batch 1 schema.

## Style pass

The complete-sentence criterion found violations in 69 of the 111 records: 18 records in batch 1 and 51 records in batch 2, across 87 explanation and significance fields. The typical violation was a significance field written as a noun phrase or as a verb phrase with no subject, and several explanations were equation fragments with no sentence around them. Every one of those fields was rewritten as a plain complete sentence stating the same content, and two further fields were rewritten to remove padded wording. No record was downgraded for style alone, because every style violation in the statement records could be fixed by an unambiguous wording change. The clipped style remains in the batch 2 module articles, which are flagged below and were not rewritten in this pass.

## Batch 1 — draft records

| # | Record | Reason for draft |
|---|---|---|
| 9 | `GppConformalShadow.mellin_shadow` | Provenance asserts a known classical result, but the only citation is celestial context and the record itself flags that no classical Mellin source is named. It returns to prose-complete when a real Mellin-reflection source is cited. |
| 25 | `GppECorrOperatorWeight.eCorrWeight_rhoBar` | The label `gpp-native-novel` is not yet conservative, because the record's own audit flag leaves open whether the theorem is a formulation or an unfolding of the definition. It returns when that question is settled or the label is lowered. |
| 31 | `GppECorrFinitePacketNoGo.autocorr_core_lag_ge` | The label `gpp-native-novel` overstates the theorem, because the provenance note states that the support mechanism is elementary and only the window and screening framing is GPP's. It returns when the label is lowered or the framing claim is separated from the theorem claim. |
| 45 | `GppLatticeShadow.lattice_delay_split` | Provenance asserts a known classical result, but no classical Eisenstein source is cited and the record flags the novelty question between the GPP celestial framing and classical Eisenstein theory. It returns when the classical source is cited and the novelty question is settled. |
| 46 | `GppAlternatingHarmonic.tendsto_alternating_harmonic_log_two` | Provenance asserts a classical transcribed result, but the record carries no citation at all. It returns when a classical or Mathlib source for the series is cited. |

Every other batch 1 record passes after the wording fixes listed in the appendix. The fixes in this batch removed stronger claims than the statements make, including an exactness claim for dilation isometry where the theorem proves one direction only, a reversed half-line direction for Weyl inversion, a Hilbert-adjoint reading where the statement contains complex conjugation, and a general L-function claim where the statement concerns centred coordinates. Hypotheses that the explanations omitted, such as x ≠ 0, x > 0, positive denominators, and integrability conditions, are now named in the explanations.

## Batch 2 — draft records

| # | Record | Reason for draft |
|---|---|---|
| 9 | `GppMellin.power_law_classification` | The citation is an `unknown` placeholder, so the provenance label asserting a known or classical result is unsupported. It returns to prose-complete when a real source is cited. |
| 10 | `GppMellin.scale_shadow_norm_sq` | The citation is an `unknown` placeholder, so the provenance label asserting a known or classical result is unsupported. It returns to prose-complete when a real source is cited. |
| 14 | `GppArithmeticTemperedPrincipalSeries.centeredTempered_iff_principal` | The citation is an `unknown` placeholder, so the provenance label asserting a known or classical result is unsupported. It returns to prose-complete when a real source is cited. |
| 16 | `GppPrimePatiSalamSpectrum.chiral_family_dimension` | Provenance asserts a classical or known result, but the only citation is a GPP manuscript, so no external source supports the label. It returns to prose-complete when the classical source is cited, or when the label is lowered to what the record supports. |
| 17 | `GppPrimePatiSalamSpectrum.left_quark_charges` | Provenance asserts a classical or known result, but the only citation is a GPP manuscript, so no external source supports the label. It returns to prose-complete when the classical source is cited, or when the label is lowered to what the record supports. |
| 18 | `GppPrimePatiSalamSpectrum.cubic_hypercharge_anomaly_zero` | Provenance asserts a classical or known result, but the only citation is a GPP manuscript, so no external source supports the label. It returns to prose-complete when the classical source is cited, or when the label is lowered to what the record supports. |
| 19 | `GppPrimePatiSalamSpectrum.su3_sq_hypercharge_anomaly_zero` | Provenance asserts a classical or known result, but the only citation is a GPP manuscript, so no external source supports the label. It returns to prose-complete when the classical source is cited, or when the label is lowered to what the record supports. |
| 20 | `GppPatiSalamHypercharge.right_quark_doublet_weights` | Provenance asserts a classical or known result, but the only citation is a GPP manuscript, so no external source supports the label. It returns to prose-complete when the classical source is cited, or when the label is lowered to what the record supports. |
| 21 | `GppPatiSalamHypercharge.deltaR_neutral_component` | Provenance asserts a classical or known result, but the only citation is a GPP manuscript, so no external source supports the label. It returns to prose-complete when the classical source is cited, or when the label is lowered to what the record supports. |
| 24 | `GppSM.three_generations_of_link6_and_anomaly` | The record is a proved conditional theorem, so the label `conjecture/named open proposition` misstates its status, and the Boyle–Turok citation has no title. It returns when the label states the conditional status plainly and the citation is completed. |
| 25 | `GppSMAnomalyGlobalConjugacyLock.anomalyFree_iff_all_orientations_locked` | The label `GPP-native novel result` is asserted while the record itself states that the label is pending a literature audit, and the only citation is a GPP manuscript cited in other modules. Novelty is not conservative until the literature audit is done. |
| 26 | `GppSMAnomalyGlobalConjugacyLock.no_single_Q_conjugacy_flip` | The same novelty question as the locking theorem applies to this corollary, and the only citation is a GPP manuscript cited in other modules. It returns with the locking theorem after the literature audit. |
| 27 | `GppCPTSheetElectroweakAnomalyBookkeeping.BminusL_preserved` | The citation is an `unknown` placeholder, so the provenance label asserting a known or classical result is unsupported. It returns to prose-complete when a real source is cited. |
| 28 | `GppCPTSheetElectroweakAnomalyBookkeeping.two_sheet_oriented_baryon_change_adds` | The citation is an `unknown` placeholder, so the provenance label asserting a known or classical result is unsupported. It returns to prose-complete when a real source is cited. |
| 31 | `GppKoide.koide_epsilon_eq_sqrt_two` | Provenance asserts a known result, but the theorem is the elementary identity that a nonnegative square root of 2 is √2, and the only citation is a GPP manuscript. It returns when the label is lowered to the elementary statement or a Koide source is cited for the context. |
| 32 | `GppYangMillsMassGap.open_yang_mills_mass_gap` | The declaration is a `True` stub for an open problem, and a stub is not prose-complete encyclopedia content. It also cites only a GPP manuscript for the problem statement. It remains draft until the entry is written as an open-problem entry with a real source for the problem. |
| 33 | `GppYangMillsMassGap.open_yang_mills_existence` | The declaration is a `True` stub for an open problem, and a stub is not prose-complete encyclopedia content. It also cites only a GPP manuscript for the problem statement. It remains draft until the entry is written as an open-problem entry with a real source for the problem. |
| 34 | `GppYangMillsMassGap.casimirFundamentalSU_su3` | Provenance asserts a classical or known result, but the only citation is a GPP manuscript, so no external source supports the label. It returns to prose-complete when the classical source is cited, or when the label is lowered to what the record supports. |
| 35 | `GppYangMillsMassGap.mass_gap_ratio_su3_k1` | Provenance asserts a classical or known result, but the only citation is a GPP manuscript, so no external source supports the label. It returns to prose-complete when the classical source is cited, or when the label is lowered to what the record supports. |
| 36 | `GppYangMillsMassGap.mass_gap_ratio_strict_anti` | Provenance asserts a classical or known result, but the only citation is a GPP manuscript, so no external source supports the label. It returns to prose-complete when the classical source is cited, or when the label is lowered to what the record supports. |
| 37 | `GppYangMillsMassGap.central_charge_pos` | Provenance asserts a classical or known result, but the only citation is a GPP manuscript, so no external source supports the label. It returns to prose-complete when the classical source is cited, or when the label is lowered to what the record supports. |
| 38 | `GppTransferGap.TransferData.cluster_le` | The citation is an `unknown` placeholder, so the provenance label asserting a known or classical result is unsupported. It returns to prose-complete when a real source is cited. |
| 39 | `GppTransferGap.TransferData.gap_le_of_cluster` | The citation is an `unknown` placeholder, so the provenance label asserting a known or classical result is unsupported. It returns to prose-complete when a real source is cited. |
| 40 | `GppTransferGap.TransferData.uniform_cluster_iff` | The citation is an `unknown` placeholder, so the provenance label asserting a known or classical result is unsupported. It returns to prose-complete when a real source is cited. |
| 41 | `GppTransferGap.TransferData.spectrum_subset_of_gap_le` | The citation is an `unknown` placeholder, so the provenance label asserting a known or classical result is unsupported. It returns to prose-complete when a real source is cited. |
| 45 | `GppSchurComplementGapCertificate.schur_gap_certificate` | The label `GPP-native novel result` is asserted while the record itself states that the label is pending a literature audit, and the citation is an `unknown` placeholder. Novelty is not conservative until the literature audit is done and a source is cited. |
| 46 | `GppSU3Holonomy.lieSpan_XY_eq_su3` | The citation is an `unknown` placeholder, so the provenance label asserting a known or classical result is unsupported. It returns to prose-complete when a real source is cited. |
| 47 | `GppQuaternionicHopf.clutch_mem_SU2` | The citation is an `unknown` placeholder, so the provenance label asserting a known or classical result is unsupported. It returns to prose-complete when a real source is cited. |
| 54 | `GppCayleyDickson.hurwitz_dimensions_arith` | Provenance asserts a classical or known result, but the only citation is a GPP manuscript, so no external source supports the label. It returns to prose-complete when the classical source is cited, or when the label is lowered to what the record supports. |
| 57 | `GppCelestialOPE.opeCoeff_comm` | Provenance asserts a classical or known result, but the only citation is a GPP manuscript, so no external source supports the label. It returns to prose-complete when the classical source is cited, or when the label is lowered to what the record supports. |
| 58 | `GppCelestialOPE.opeCoeff_softResidue₁` | Provenance asserts a classical or known result, but the only citation is a GPP manuscript, so no external source supports the label. It returns to prose-complete when the classical source is cited, or when the label is lowered to what the record supports. |
| 59 | `GppCelestialOPE.opeCoeff_softResidue_k` | Provenance asserts a classical or known result, but the only citation is a GPP manuscript, so no external source supports the label. It returns to prose-complete when the classical source is cited, or when the label is lowered to what the record supports. |

Every other batch 2 record passes after the wording fixes listed in the appendix. Four quoted statements were incomplete and were completed from the pinned source: the bodies of `HurwitzDimensionHypothesis` and `HurwitzClassification`, the fields of `ocEquivO8`, and the conclusion of `no_uniform_gap_diag_family`, whose quoted statement ended inside a proof term. Three provenance labels misstated proved conditional theorems as conjectures or classical counting as a classical result, and those labels were corrected. Hypotheses fields that described section variables incorrectly were corrected from the source.

## Canon checks

No record in either batch states s = Δ as conditional. The batch 1 records that concern the identification state that the Lean theorems take the identification as a named hypothesis and that the derivation is incomplete, which is the correct statement. No record claims that a mass or a mass gap is derived. The Yang–Mills records state that the ratio theorems concern a defined function and that existence and the gap are open, and the Standard Model records state that charges and masses are inputs or reproductions rather than derivations. No citation in either batch contains an invented arXiv identifier, DOI, or year. Unknown titles, years, and identifiers are labelled unknown in every case found.

## Article-level and batch-level flags

These issues are flagged for the article pass. No article was rewritten in this audit.

- Batch 2 schema. Batch 2 statement records use a different schema from batch 1. They carry free-text provenance labels instead of the controlled label vocabulary, hypotheses and search terms as single strings instead of lists, citations with a single reference string instead of structured fields, and no authors field, no provenance note, and no audit-flags field. The file is also a bare list with no pinned commit recorded at the top level. The records must be normalized to the batch 1 schema before they are published as encyclopedia entries, and the normalization must not drop the unknown-citation information that the draft verdicts above depend on.
- Batch 2 module articles. All 33 module articles are clipped list-form entries of roughly 90 to 200 words, built from a purpose line, a list of declaration names, and a scope line. They do not meet the complete-sentence encyclopedia standard that the concept articles meet, and they need full prose. The batch 1 module articles are fuller, at roughly 210 to 650 words, and do not have this problem to the same degree.
- Batch 2 article placement and citation rendering. Batch 2 concept articles place provenance and citations at the end rather than opening with provenance and search terms as batch 1 articles do. Citation lines render unknown years and titles inline in a form that reads as unfinished text, and the article pass should render unknown fields cleanly without inventing values.
- Batch 1 internal process detail. The `ShadowTheory` module article contains internal process detail, including build-order and audit history, that is not timeless encyclopedia prose and should be removed or moved to a provenance note. The `ECorrSelectorGrowth` module article still describes `PaleyWienerAnnihilatorExists` as an open proposition in its body while recording elsewhere that the proposition is proved, and the body should be brought into agreement with the proved status.
- Batch 1 exposition boundary. The disk-coordinate concept article correctly labels the hemisphere and anti-origin geometry as exposition with no Lean module at the pin. That boundary is stated in the article and must be preserved in any later edit, so that the proved unit-circle facts are not read as proving the hemisphere formulation.
- Citation completion work. The draft records above name the exact citation and novelty work that returns each record to prose-complete. The largest single item is the classical-source work for batch 2, where 14 records cite an unknown placeholder and 14 records assert a classical or known label on a GPP manuscript alone. The three GPP-native novelty labels in batch 2 and the two in batch 1 need literature audits or lowered labels, and no novelty label in either batch should be strengthened until those audits are done.

## Appendix — edits applied to statements.json

Each entry lists the record and every field changed in that record. Entry-state downgrades are listed in the draft tables above and are not repeated here. In total, 181 field edits were applied: 92 in the first pass, including 37 entry-state downgrades, 87 in the complete-sentence style pass, and 2 plain-wording replacements.

### Batch 1 (`rh/`)

- #0 `GppShadowTheory.riemannHypothesis_of_s_eq_delta`: why_it_matters.
- #1 `GppShadowTheory.principalSeries_of_shadowTheory`: explanation, why_it_matters.
- #2 `GppShadowTheory.rh_of_identification`: why_it_matters.
- #3 `GppShadowTheory.arp_of_identification`: why_it_matters.
- #4 `GppShadowTheory.modelIdentification_iff_arp`: why_it_matters.
- #5 `GppShadowTheory.shadowZeta_reflectionPositive_iff_arp`: why_it_matters.
- #6 `GppShadowTheory.gram_im_eq_zero`: explanation, why_it_matters.
- #7 `GppConformalShadow.shadow_shadow`: explanation.
- #8 `GppConformalShadow.shadow_cpow`: explanation, why_it_matters.
- #10 `GppConformalShadow.integral_norm_sq_shadow`: explanation, why_it_matters.
- #11 `GppCayleyShadowAdjointBridge.beta_shadow_eq_inv`: why_it_matters.
- #12 `GppCayleyShadowAdjointBridge.beta_shadow_eq_adjoint_iff_critical`: explanation, why_it_matters.
- #14 `GppRiemannCayleyUnitarityBoundary.cayley_eq_one_iff`: explanation.
- #15 `GppRiemannCayleyUnitarityBoundary.reflected_cayley_norm_sq_reciprocal`: explanation.
- #16 `GppRiemannCayleyUnitarityBoundary.cayley_right_shift_defect`: explanation, why_it_matters.
- #17 `GppCenteredPS.psCasimir_ge_one_iff`: why_it_matters.
- #18 `GppCenteredPS.psCasimir_line`: why_it_matters.
- #19 `GppCenteredPS.reflect_iff`: why_it_matters.
- #20 `GppConformalGroup.weyl_weyl`: explanation, why_it_matters.
- #21 `GppConformalGroup.dil_isometry`: explanation, why_it_matters.
- #22 `GppConformalGroup.weyl_isometry_Ioi`: explanation, why_it_matters.
- #24 `GppConstantWeightObstruction.no_constant_weight_of_ratio_separation`: why_it_matters.
- #25 `GppECorrOperatorWeight.eCorrWeight_rhoBar`: explanation, why_it_matters.
- #26 `GppECorrOperatorWeight.eCorrWeight_const`: why_it_matters.
- #29 `GppECorrSewingSelector.exists_even_representative`: explanation, why_it_matters.
- #31 `GppECorrFinitePacketNoGo.autocorr_core_lag_ge`: why_it_matters.
- #32 `GppECorrFinitePacketNoGo.cos_mul_annihilator`: why_it_matters.
- #33 `GppECorrFinitePacketNoGo.exists_ecorrWeight_even_continuous_logGrowth_packetValues_eq_not_ae_rhoBar`: explanation.
- #34 `GppECorrPaleyWienerFalsifier.paleyWienerAnnihilatorExists`: explanation, why_it_matters.
- #35 `GppECorrPaleyWienerFalsifier.selector_intersection_nontrivial`: explanation.
- #36 `GppECorrSelectorGrowth.twoPacket_sign_separation`: explanation, why_it_matters.
- #37 `GppSewingFormSpec.Qspec_eq_Qlag`: explanation.
- #38 `GppSewingFormSpec.Qspec_consistent`: explanation.
- #39 `GppSewingFormSpec.coeff_eq_zeta`: explanation, why_it_matters.
- #42 `GppSewingAdjunctionIndependence.globalCompat_not_archTrivial`: explanation.
- #43 `GppWeilCriterion.rh_iff_weil_pairedForm_nonneg`: explanation, why_it_matters.
- #44 `GppWeilCriterion.involution_fixed_of_pairedForm_nonneg`: explanation, why_it_matters.
- #46 `GppAlternatingHarmonic.tendsto_alternating_harmonic_log_two`: why_it_matters.

### Batch 2 (`celestial-sm-ym-string/`)

- #0 `GppConformalShadowPrincipalSeries.conformalShadow_involutive`: why_it_matters.
- #1 `GppConformalShadowPrincipalSeries.conformalShadow_eq_conj_iff`: why_it_matters.
- #2 `GppConformalShadowPrincipalSeries.one_dimensional_shadow_eq_arithmetic`: why_it_matters.
- #3 `GppConformalShadowPrincipalSeries.one_dimensional_shadow_eq_conj_iff`: why_it_matters.
- #4 `GppConformalShadowPrincipalSeries.doubled_arithmetic_shadow_eq_two_dimensional`: why_it_matters.
- #5 `GppConformalShadowPrincipalSeries.antiLinearShadow_fixed_iff`: why_it_matters.
- #6 `GppPSSShadowTransform.shadow_translate`: why_it_matters, why_it_matters.
- #7 `GppPSSShadowTransform.shadow_dilate`: explanation.
- #8 `GppPSSShadowTransform.shadow_masslessPrimary_of_kernelIdentity`: provenance_label, explanation, why_it_matters.
- #11 `GppConformalPrimaryWavefunction.mellin_planeWave_eq`: why_it_matters.
- #13 `GppHalfDensityDilation.norm_eigen_eq_one_iff_shadow`: hypotheses, why_it_matters.
- #15 `GppPrincipalSeriesDilationBridge.celestial_principal_iff_dilation_unitary`: explanation, why_it_matters.
- #16 `GppPrimePatiSalamSpectrum.chiral_family_dimension`: explanation, why_it_matters.
- #17 `GppPrimePatiSalamSpectrum.left_quark_charges`: why_it_matters.
- #18 `GppPrimePatiSalamSpectrum.cubic_hypercharge_anomaly_zero`: why_it_matters.
- #19 `GppPrimePatiSalamSpectrum.su3_sq_hypercharge_anomaly_zero`: why_it_matters.
- #21 `GppPatiSalamHypercharge.deltaR_neutral_component`: why_it_matters.
- #22 `GppSM.exactly_three_doublings`: provenance_label, explanation, why_it_matters.
- #23 `GppSM.HurwitzDimensionHypothesis`: statement, explanation, why_it_matters.
- #24 `GppSM.three_generations_of_link6_and_anomaly`: explanation, why_it_matters.
- #25 `GppSMAnomalyGlobalConjugacyLock.anomalyFree_iff_all_orientations_locked`: why_it_matters.
- #26 `GppSMAnomalyGlobalConjugacyLock.no_single_Q_conjugacy_flip`: why_it_matters.
- #27 `GppCPTSheetElectroweakAnomalyBookkeeping.BminusL_preserved`: why_it_matters.
- #28 `GppCPTSheetElectroweakAnomalyBookkeeping.two_sheet_oriented_baryon_change_adds`: explanation, why_it_matters.
- #29 `GppWeinbergSU5.weinberg_su5`: explanation, why_it_matters.
- #30 `GppRelationalChargeFiniteFockToy.fock_basis_spectrum`: why_it_matters.
- #31 `GppKoide.koide_epsilon_eq_sqrt_two`: explanation, why_it_matters.
- #32 `GppYangMillsMassGap.open_yang_mills_mass_gap`: explanation.
- #33 `GppYangMillsMassGap.open_yang_mills_existence`: explanation, why_it_matters.
- #34 `GppYangMillsMassGap.casimirFundamentalSU_su3`: why_it_matters.
- #35 `GppYangMillsMassGap.mass_gap_ratio_su3_k1`: explanation, why_it_matters.
- #36 `GppYangMillsMassGap.mass_gap_ratio_strict_anti`: why_it_matters.
- #37 `GppYangMillsMassGap.central_charge_pos`: why_it_matters.
- #38 `GppTransferGap.TransferData.cluster_le`: hypotheses, explanation.
- #39 `GppTransferGap.TransferData.gap_le_of_cluster`: why_it_matters.
- #41 `GppTransferGap.TransferData.spectrum_subset_of_gap_le`: why_it_matters.
- #42 `GppTransferGap.TransferData.no_uniform_gap_diag_family`: statement, explanation, why_it_matters.
- #43 `GppHaarGaugeProjection.haarAvg_idempotent`: hypotheses.
- #44 `GppHaarGaugeProjection.haarAvg_idempotent_iff_mass_one`: explanation, why_it_matters.
- #45 `GppSchurComplementGapCertificate.schur_gap_certificate`: explanation, why_it_matters.
- #46 `GppSU3Holonomy.lieSpan_XY_eq_su3`: why_it_matters.
- #47 `GppQuaternionicHopf.clutch_mem_SU2`: why_it_matters.
- #48 `GppCayleyDickson.nsq_mul_oc`: why_it_matters.
- #49 `GppCayleyDickson.not_assoc_oc`: why_it_matters.
- #50 `GppCayleyDickson.alt_left_oc`: explanation, why_it_matters.
- #51 `GppCayleyDickson.tri_oc`: why_it_matters.
- #52 `GppCayleyDickson.HurwitzClassification`: statement, explanation, why_it_matters.
- #53 `GppCayleyDickson.dimension_mem_of_hurwitz`: provenance_label, why_it_matters.
- #54 `GppCayleyDickson.hurwitz_dimensions_arith`: explanation, why_it_matters.
- #55 `GppOctonion.ocEquivO8`: statement, explanation, why_it_matters.
- #56 `GppDivisionAlgebras.critical_brane_dimensions`: why_it_matters.
- #57 `GppCelestialOPE.opeCoeff_comm`: why_it_matters.
- #58 `GppCelestialOPE.opeCoeff_softResidue₁`: why_it_matters, explanation.
- #59 `GppCelestialOPE.opeCoeff_softResidue_k`: why_it_matters.
- #60 `GppCelestialGaussian.not_unique_under_basic_hypotheses`: why_it_matters.
- #61 `GppCelestialGaussian.norm_G_principal_le_one`: why_it_matters.
- #62 `GppKerrCFTZeroSpin.not_cardyAllSpins`: explanation, why_it_matters.
- #63 `GppUniversalityFalsifier.not_universalityAsWritten`: why_it_matters.

- Batch 2, #7 `GppPSSShadowTransform.shadow_dilate`: why_it_matters (plain-wording replacement).
- Batch 2, #57 `GppCelestialOPE.opeCoeff_comm`: why_it_matters (plain-wording replacement).
