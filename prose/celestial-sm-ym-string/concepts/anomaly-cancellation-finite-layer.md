# Anomaly cancellation: the finite layer

*Topic: StandardModel. Source pinned at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Statements below are stated at the scope the Lean declarations prove; named hypotheses and open items are labelled as such.*


Anomaly cancellation appears in GPPVerify as exact rational and integer
bookkeeping for one generation, at three levels of strength.

At the level of coefficients, `GppPrimePatiSalamSpectrum` verifies the
one-generation sums in the left-handed Weyl convention, including a
right-handed neutrino: the SU(2)²U(1)_Y coefficient 3·(1/6) − 1/2, the
SU(3)²U(1)_Y coefficient 2·(1/6) − 2/3 + 1/3, the gravitational U(1)_Y sum,
and the cubic U(1)_Y sum all vanish (`su2_sq_hypercharge_anomaly_zero`,
`su3_sq_hypercharge_anomaly_zero`,
`gravitational_hypercharge_anomaly_zero`,
`cubic_hypercharge_anomaly_zero`). The Pati–Salam SU(4)³ count is recorded
as two 4s against two 4̄s, and each SU(2) factor sees four Weyl doublets,
the even parity count relevant to the Witten anomaly. These are identities
among the standard charge assignments; they check the assignments, they do
not derive them.

At the level of discrete choices, `GppSMAnomalyGlobalConjugacyLock` proves
a locking theorem by finite exhaustion: within the fixed multiplet content
Q, u^c, d^c, L, e^c and fixed charge magnitudes, if each multiplet may
independently be replaced by its conjugate representation, then
simultaneous cancellation of the five anomaly coefficients permits exactly
two sign patterns — all standard or all conjugated
(`anomalyFree_iff_all_orientations_locked`,
`anomaly_free_has_only_two_global_choices`, `no_single_Q_conjugacy_flip`).
The module states its scope explicitly: this is not a classification of
anomaly-free gauge theories or hypercharge assignments.

At the level of topological transitions,
`GppCPTSheetElectroweakAnomalyBookkeeping` encodes ΔB = ΔL = N_gen·k for
winding number k as definitions — the anomaly coefficient is standard QFT
input, not derived — and proves the two-sheet consequences: B − L is
preserved, B + L changes by 2·N_gen·k, the mirror sheet with index −k has
opposite conventional changes, the conventional changes cancel between
sheets, and the orientation-weighted relational changes add. No module here
constructs the chiral anomaly from a path integral or an index theorem.

The provenance of this article is classical transcribed (coefficient sums); GPP-native novel result claimed only for the finite conjugacy-lock exhaustion at its stated scope (audit flag: novelty vs literature not independently checked).

## Citations
- Daniel Toupin (Golden Physics Project) (unknown (version cited, year not given in source)), *Which Way Is Forward? (v18/v19 as cited in module headers)*. It is a GPP manuscript cited in PatiSalamHypercharge.lean and Spin102ChiralRealityCore.lean.
