# CayleyDickson

*Topic: StringTheory. Source: `GppVerify/StringTheory/CayleyDickson.lean` at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Namespace: `GppCayleyDickson`.*

The provenance of this module is definition/construction; GPP formalization of known composition-algebra identities.

## Purpose

The subject of this module is the explicit Cayley–Dickson doubling CD A iterated ℝ → Cx → Hq → Oc: anti-involution conjugation, multiplicative norm square at each level, commutativity, associativity, and alternativity pattern with non-associativity witness, spinor trilinear vanishing, and equivalences with Mathlib ℂ and ℍ.

## Main results (exact names)

- `star_mul_oc`
- `mul_star_self_oc`
- `nsq_mul_oc`
- `mul_comm_cx`
- `mul_assoc_hq`
- `not_mul_comm_hq`
- `not_assoc_oc`
- `alt_left_oc`
- `tri_oc`
- `nsq_eq_zero_oc`
- `toComplex_mul`
- `toQuaternion_mul`

## Scope and hypotheses

The module contains the construction and the identities only. The classification is a separate named hypothesis. The search terms for this module are Cayley-Dickson, octonions, composition algebra, alternative algebra.

## Citations
- J. C. Baez and J. Huerta (unknown (not given in source)), *unknown (title not given in source)*. The doubling convention and critical brane dimensions are as recorded in CayleyDickson.lean / DivisionAlgebras.lean headers.
- Daniel Toupin (Golden Physics Project) (unknown (version cited, year not given in source)), *Why String Theory Works (v4/v5 as cited in module headers)*. It is a GPP manuscript cited in StringTheory module headers.
