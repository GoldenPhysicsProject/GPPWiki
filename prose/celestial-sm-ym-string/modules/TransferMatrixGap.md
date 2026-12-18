# TransferMatrixGap

*Topic: YangMills. Source: `GppVerify/YangMills/TransferMatrixGap.lean` at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Namespace: `GppTransferGap.TransferData`.*

The provenance of this module is GPP formalization of known result; diagonal controls are GPP constructions (conservative).

## Purpose

The subject of this module is the abstract transfer-matrix gap theory in a complex Hilbert space: gap norm ρ = ‖T − P‖, clustering with C = 1, converse via n-th root argument, uniform-family equivalence, spectral confinement, and exact diagonal controls with no uniform gap.

## Main results (exact names)

- `cluster_le`
- `gap_le_of_cluster`
- `cluster_iff_gap`
- `cluster_iff_gap_exp`
- `le_neg_log_gap_iff`
- `uniform_cluster_iff`
- `no_uniform_gap_of_eigenvalues`
- `fixed_eq_proj_of_gap_lt_one`
- `spectrum_subset_of_gap_le`
- `diag_gapNorm_eq`
- `no_uniform_gap_diag_family`

## Scope and hypotheses

The hypotheses are the TransferData structure, which requires a self-adjoint contraction and an invariant unit vector. No Yang-Mills transfer matrix is constructed. The uniform bound is a hypothesis and is not a conclusion. The search terms for this module are transfer matrix, spectral gap, exponential clustering, correlation decay.

## Citations

No citation is recorded in the source for this entry, and the citation is therefore unknown.
