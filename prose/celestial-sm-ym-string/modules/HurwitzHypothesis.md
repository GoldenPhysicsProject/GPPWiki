# HurwitzHypothesis

*Topic: StringTheory. Source: `GppVerify/StringTheory/HurwitzHypothesis.lean` at GPPVerify main `29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`. Namespace: `GppCayleyDickson`.*

The provenance of this module is conjecture/named open proposition in this formalization (classical classification imported as hypothesis); unconditional dimension arithmetic.

## Purpose

The subject of this module is the Hurwitz classification as the explicit Prop HurwitzClassification over absolute-valued algebras (no associativity, unitality included), dimension consequences from the hypothesis, Green–Schwarz dimension arithmetic, and inhabitation and conclusion checks on ℝ, ℂ, ℍ.

## Main results (exact names)

- `dimension_mem_of_hurwitz`
- `hurwitz_dimensions_arith`
- `green_schwarz_classical_dimension`
- `isAbsoluteValuedAlgebra_real`
- `isAbsoluteValuedAlgebra_complex`
- `isAbsoluteValuedAlgebra_quaternion`
- `hurwitz_conclusion_real`
- `hurwitz_conclusion_complex`
- `hurwitz_conclusion_quaternion`

## Scope and hypotheses

The hard direction is imported as a hypothesis and is never an axiom. The Oc conclusion clause lacks the normed-space inhabitation that the other levels have, as the header records. The search terms for this module are Hurwitz theorem, normed division algebra, Green-Schwarz dimensions.

## Citations
- A. Hurwitz (1898), *unknown (title not given in source)*. It is cited in module headers as Hurwitz 1898.
- A. A. Albert (1947), *unknown (title not given in source)*. It is cited in HurwitzHypothesis.lean header.
- K. Urbanik and F. B. Wright (1960), *unknown (title not given in source)*. It is cited in HurwitzHypothesis.lean header.
- Daniel Toupin (Golden Physics Project) (unknown (version cited, year not given in source)), *Why String Theory Works (v4/v5 as cited in module headers)*. It is a GPP manuscript cited in StringTheory module headers.
