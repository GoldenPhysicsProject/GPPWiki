# GPPWiki round-2 REST-TOPICS report

The batch contains eighty new prose entries and twenty-two audited draft entries, for a total of one hundred and two records in `prose/rest-topics.json`. The pinned commit is `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`, as recorded in `coverage.json`. Every new entry was selected from declarations whose recorded entry state was `generated`, so no prose-complete entry was rewritten. Within each topic, generated entries were ranked by their recorded number of dependents in descending order, with the slug as the deterministic tie-breaker.

## Allocation of the eighty new entries

The allocation follows topic size while prioritising QuantumFieldTheory, root, and Certificates, which had no prose-complete entries, and Gunter, which also had none. The counts are QuantumFieldTheory 14, root 11, Certificates 8, GeneralRelativity 10, YangMills 8, StringTheory 12, Analysis 6, Cosmology 2, QuantumInformation 1, ThreadWeilParity 4, ThreadWeilSemibound 1, Gunter 2, ThreadS 1, and these counts sum to eighty.

## Draft audits

The twenty-two drafts comprise thirteen YangMills drafts, four StringTheory drafts, and five RiemannHypothesis drafts. Each draft was checked against its exact statement, its hypotheses were restored where the draft omitted them, fragmentary prose was completed, and every audited record was upgraded to `prose-complete` with the self-audit marker of this lane and the date 2026-12-18. A self-audit is a weaker check than an independent audit, and the marker says so in words.

- `gpp-quaternionic-hopf-clutch-mem-su2` (YangMills): The hypothesis that q is nonzero was restored to the explanation.
- `gpp-schur-complement-gap-certificate-schur-gap-certificate` (YangMills): The recorded novelty label was not retained, because the pinned record contains no citation or literature audit supporting novelty.
- `gpp-su3-holonomy-lie-span-xy-eq-su3` (YangMills): The unsupported bundle-scope sentence was replaced by a statement of what the equality does and does not construct.
- `gpp-transfer-gap-transfer-data-cluster-le` (YangMills): The explanation was completed and the decay claim was limited to the stated bound.
- `gpp-transfer-gap-transfer-data-gap-le-of-cluster` (YangMills): All hypotheses, including the positivity of r and the nonnegativity of C, were restored.
- `gpp-transfer-gap-transfer-data-spectrum-subset-of-gap-le` (YangMills): The hypothesis on the gap norm was restored and the conclusion was stated as the exact disjunction.
- `gpp-transfer-gap-transfer-data-uniform-cluster-iff` (YangMills): The quantifier order and the nonnegativity of the uniform constant were stated explicitly.
- `gpp-yang-mills-mass-gap-casimir-fundamental-su-su3` (YangMills): The explanation was completed to name the function being evaluated.
- `gpp-yang-mills-mass-gap-central-charge-pos` (YangMills): The lower-bound hypotheses on k and dim were restored.
- `gpp-yang-mills-mass-gap-mass-gap-ratio-strict-anti` (YangMills): The hypotheses were restored and the physical reading was explicitly separated from the proved rational monotonicity.
- `gpp-yang-mills-mass-gap-mass-gap-ratio-su3-k1` (YangMills): The explanation was confirmed and the absence of a physical mass-gap claim was made explicit.
- `gpp-yang-mills-mass-gap-open-yang-mills-existence` (YangMills): The stub status and the trivial formal statement were made explicit so that the open problem cannot be read as proved.
- `gpp-yang-mills-mass-gap-open-yang-mills-mass-gap` (YangMills): The stub status, the trivial formal statement, and the conjectural status of the displayed formula were made explicit.
- `gpp-cayley-dickson-hurwitz-dimensions-arith` (StringTheory): The draft was confirmed against the statement and completed as full sentences.
- `gpp-celestial-ope-ope-coeff-comm` (StringTheory): The universal quantification over both complex arguments was restored.
- `gpp-celestial-ope-ope-coeff-soft-residue-k` (StringTheory): The punctured-neighbourhood limit and the absence of a side condition on b were stated explicitly.
- `gpp-celestial-ope-ope-coeff-soft-residue1` (StringTheory): The omitted hypothesis on b was restored.
- `gpp-alternating-harmonic-tendsto-alternating-harmonic-log-two` (RiemannHypothesis): The partial-sum range was stated explicitly and the GPP framing was separated from the classical identity.
- `gpp-conformal-shadow-mellin-shadow` (RiemannHypothesis): The universal quantification was restored, and the external citation relation was corrected from a GPP paper to a context citation.
- `gpp-e-corr-finite-packet-no-go-autocorr-core-lag-ge` (RiemannHypothesis): The lag hypothesis was restored and the screening reading was labelled as the GPP formulation.
- `gpp-e-corr-operator-weight-e-corr-weight-rho-bar` (RiemannHypothesis): The draft was confirmed, including its explicit non-selection scope.
- `gpp-lattice-shadow-lattice-delay-split` (RiemannHypothesis): The nonzero hypothesis on τ was restored and the prime-delay reading was labelled as framing rather than as part of the identity.

## Canon decisions

The Yang-Mills existence and mass-gap declarations remain labelled as stubs, their formal statements are the trivial proposition True, and the mass-gap formula is presented only as a recorded conjecture. The Riemann Hypothesis strip proposition and the atom-weight-one proposition are labelled conjecture-open because their definitions supply no proof. The Schur-complement certificate was moved from the recorded novelty label to unclassified-audit-pending because the pinned record contains no citation or literature audit supporting novelty. New proved results without provenance evidence in the pinned record are likewise unclassified-audit-pending, and no novelty is asserted for them. Citations were copied only from the pinned record, unknown bibliographic fields remain null, and entries with no recorded citation carry an empty citation list together with a provenance note saying that no citation is claimed.

## Limitations

Several definition records in the pinned data give a signature and a docstring but no defining body, and the prose for those entries states only the defined object and its recorded scope without inventing component values or formulas. The recorded dependents count can be inflated for generic names such as Measure and volume, because name resolution in the extraction is not namespace-perfect, and the ranking nevertheless follows the recorded count exactly as instructed. No existing gppwiki-build script was executed, and nothing was pushed.

## Self-audit

A validation pass confirmed one hundred and two unique records, eighty new entries disjoint from the twenty-two drafts, provenance labels inside the required enum, nonempty aliases, complete-sentence terminal punctuation in every explanation, why-it-matters field, and provenance note, and an audit marker on every record. The validation also confirmed that every retained citation identifies a work by title, arXiv identifier, DOI, URL, or authors with a year.
