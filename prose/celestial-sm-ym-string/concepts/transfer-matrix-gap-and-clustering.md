# Transfer-matrix gap and exponential clustering

*Topic: YangMills. Source pinned at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Statements below are stated at the scope the Lean declarations prove; named hypotheses and open items are labelled as such.*


`GppTransferGap` formalizes the abstract equivalence between a spectral gap
for a transfer matrix and exponential clustering of correlations, in a
general complex Hilbert space. The data, `TransferData H`, are a
self-adjoint contraction T with 0 ≤ T ≤ 1 and a unit vector Ω with
TΩ = Ω. Writing P for the rank-one projection onto ℂΩ and S = T − P for the
restriction to Ω^⊥ extended by zero, the gap norm is ρ = ‖S‖ and the gap
is Δ = −log ρ.

The proved statements are the standard ones, with constants made exact.
Clustering holds with constant C = 1: |⟨A, TⁿB⟩ − ⟨A,Ω⟩⟨Ω,B⟩| ≤
ρⁿ‖A‖‖B‖ for every n (`cluster_le`). Conversely, clustering with any
constant C ≥ 0 at rate r > 0 forces ρ ≤ r (`gap_le_of_cluster`, by the
n-th root argument along n = 2^k), so clustering with C = 1, clustering
with some C, and ρ ≤ r are equivalent (`cluster_iff_gap`,
`cluster_iff_gap_exp` for r = e^(−m)), and Δ is the optimal rate
(`le_neg_log_gap_iff`). For a family of data indexed by a parameter L —
the lattice-size situation — a uniform clustering constant chosen before L
is equivalent to a uniform bound ρ_L ≤ e^(−m) for all L
(`uniform_cluster_iff`); the quantifier order is the content. Controls are
included: an eigenvector orthogonal to Ω with eigenvalue λ gives |λ| ≤ ρ, a
family with eigenvalues tending to 1 has no uniform gap, and the diagonal
family diag(1, 1 − 1/(L+2)) realizes that failure with gap norm computed
exactly. If ρ < 1 then 1 is a simple eigenvalue
(`fixed_eq_proj_of_gap_lt_one`), and ρ ≤ r confines the spectrum to
{1} ∪ closedBall(0, r) (`spectrum_subset_of_gap_le`).

The scope is the abstract operator layer. No Yang–Mills transfer matrix is
constructed, no lattice gauge theory is defined, and the uniform bound
that a continuum mass gap would require is the hypothesis of the
equivalence, not its conclusion.

The provenance of this article is GPP formalization of known result (abstract gap/clustering equivalence); controls are GPP constructions (conservative).

## Citations

No citation is recorded in the source for this entry, and the citation is therefore unknown.
