# GPPWiki

An encyclopedia of [GPPVerify](https://github.com/GoldenPhysicsProject/GPPVerify), the Lean 4 formalization library of the Golden Physics Project: conceptual articles and a dependency web covering its statements, modules, and concepts.

## What this will contain

- **An article for every Lean statement.** Each theorem, lemma, definition, structure, and named open proposition gets its own page: what it says in plain language, why it matters, what it depends on, what depends on it, and a link to the exact source.
- **An article for every module.** What the module is for, the idea it formalizes, its main results, and where it sits in the whole.
- **Concept articles.** The ideas that span modules — the fold, shadow holography, s = Δ, the anti-origin, prime sewing, reflection positivity — written as conceptual prose, with every claim linked to the statements that back it.
- **A dependency web.** An interactive graph of modules and statements: imports, proof dependencies, and conceptual links, filterable by topic, so the shape of the whole library is visible at a glance.
- **Reading paths.** Guided routes through the library for different readers: the s = Δ route, the celestial holography route, the Standard Model route, the Yang–Mills route.
- **Search.** Everything is searchable and findable: names, namespaces, aliases, statement text, docstrings, conceptual prose, modules, topics, authors, and provenance labels, with a stable address for every entry.
- **Figures.** Diagrams, visualizations, tables, and plots wherever they genuinely help: dependency mini-graphs, fold and disk diagrams, spectra, tables of constants and cases, and plots made from the work's own data, each accurately labelled with its source.
- **Interactive simulations.** Where a mechanism is genuinely explorable, a small interactive simulation computes the actual mathematics: the fold and unit-circle disk, the shadow involution, prime windows and sewing, Virasoro modes, and the dependency web itself. Parameters and ranges are labelled, exact and illustrative parts are distinguished, and no simulation is presented as proof.
- **Citations and provenance.** Every entry explains what the result is and what it does, cites the underlying work — GPP papers and other authors' work alike — and carries a provenance label: GPP-native novel result, GPP formalization of a known result, external result imported or cited, classical result transcribed, definition or construction, falsifier or no-go, conjecture or named open proposition, stub, or numerical evidence.

## Canon rules

- We claim what we have done and nothing more. Every article states what is proved, names its hypotheses, and labels conjectures as conjectures.
- No article may assert more than its linked Lean statement proves. Conceptual prose explains; the kernel decides.
- Counts are exact and generated from the source tree, never hand-typed.
- Articles are regenerated from GPPVerify at a pinned commit, and every page names that commit.

## Architecture

1. **Extract.** Parse GPPVerify source and Lean environment data: declarations, docstrings, statements, module imports, and proof dependencies. The existing Lean blueprint is a curated narrative source for concept articles; GPPWiki adds complete per-statement coverage and the generated dependency web.
2. **Explain.** Generate conceptual prose per statement and module from the extracted facts, checked against the statement itself.
3. **Link.** Build the dependency graph: statement → statement, module → module, concept → statement.
4. **Publish.** Static site with search, graph explorer, and article pages, rebuilt whenever GPPVerify main moves. The encyclopedia becomes [lean.goldenphysics.org](https://lean.goldenphysics.org), with the existing blueprint retained under `/blueprint/` as the curated narrative layer.
5. **Android.** An Android app reading the same generated article and graph data, with offline search and reading.

## Design

Professional encyclopedia presentation with a futuristic interface: precise typography, a navigable dependency web, fast full-text and statement search, article pages with statement, explanation, dependencies, and source side by side, and reading paths through the library. No slogans; the content carries it. The standard throughout is timeless, clear, descriptive, explanatory professional perfection, with no corners cut on accuracy, citations, labels, or design; entries that do not yet meet it are labelled as drafts. The prose carries no word fluff and no half sentences or shortened fragments; everything is written fully, in complete sentences.

## Status

Repository created 2026-12-18. Prototype first: flagship results and the s = Δ modules, then every module, then every statement.

Golden Physics Project — [goldenphysics.org](https://goldenphysics.org)
