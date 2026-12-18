# GPPWiki extraction pipeline

This directory extracts the structured data behind the GPPWiki encyclopedia
from the Lean library `GoldenPhysicsProject/GPPVerify`. Every record is
generated mechanically from source at a pinned commit. Nothing in the output
is hand-typed, and no field is guessed: where the source does not determine a
value, the record says so (`null`, an empty list, or the provenance label
`unknown` / `unclassified — audit pending`) rather than approximating it.

The exact counts for the current extraction — modules, proved, stubs,
axioms, in that order — live in `data/counts.json`, generated from the pinned
tree. This README deliberately does not restate them, so it cannot go stale
against the tree it describes.

## Running it

```sh
cd ~/workspace/gppwiki-build/extraction
python3 extract.py            # resolve current main, fetch, extract
python3 extract.py --offline  # re-extract from cache at the last pinned commit
python3 extract.py --ref <branch-or-sha>
```

Requirements: Python 3.10 or newer, `curl`, and the bridge PAT at
`~/.config/turbo-bridge-keys/github-pat.token`. The token is passed to curl
through a configuration on stdin (`curl -K -`); it never appears in argv,
files, or logs. Local clones of GPPVerify are never read — they go stale,
and the encyclopedia must describe the tree that is actually published.

A run does the following, in order:

1. Resolves the ref to a commit SHA through the GitHub API and fetches the
   recursive git tree for that SHA. If the tree response is truncated, the
   run stops rather than extract a partial library.
2. Downloads every `.lean` file under `GppVerify/`, the root
   `GppVerify.lean`, the blueprint `.tex` sources, and the count-validation
   surfaces (below) in a single tarball request. Files are cached in
   `cache/<blob-sha>.<ext>`, keyed by git blob SHA and verified against it,
   so a rerun downloads only blobs it has not seen. `cache/latest.json`
   records the pinned commit and the tree entries used; `--offline`
   re-extracts from that manifest with no API calls.
3. Parses each file and writes the four JSON outputs under `data/`.
4. Prints the generated counts and the validation result for every published
   surface it checked.

## Outputs

### `data/declarations.json`

One record per extracted declaration, sorted by module and line:

| Field | Meaning |
|---|---|
| `name` | Full name, including enclosing namespaces. Anonymous instances receive a synthesized `Module.instance_<line>` name; the synthesis is visible in the name itself. |
| `kind` | `theorem`, `lemma`, `def`, `structure`, `class`, `instance`, `abbrev`, `inductive`, `axiom`, `opaque`, or `alias`. |
| `module`, `file`, `line` | Dotted module name, repository-relative path, and the line where the declaration keyword sits. |
| `statement` | Signature text from the declaration keyword up to the top-level `:=` (or `where` for structures, classes, inductives, and instances; or the first pattern-matching bar). Inline comments inside the signature are preserved. |
| `docstring` | The `/-- … -/` docstring immediately preceding the declaration, allowing attribute lines between the docstring and the declaration; otherwise `null`. |
| `explanation` | The conceptual explanation mechanically available for the entry: currently the docstring, or `null` when the source provides none. It is never synthesized. |
| `status` | `proved`, `stub`, `open`, or `definition` (rules below). |
| `provenance_label` | Conservative provenance (rules below). |
| `namespace`, `topic` | Enclosing namespace (or `null`) and the top-level directory under `GppVerify/` the file belongs to. |
| `authors` | Author strings from the file header (below); empty when the header names none. |
| `aliases` | Names of `alias` declarations whose target resolves to this declaration. |
| `blueprint_refs` | Blueprint `\lean{…}` references resolving to this declaration, each with file, line, the nearest preceding `\label{…}`, and the name as written in the blueprint. |
| `citations` | Verbatim citation hints found in the docstring and the declaration text: arXiv identifiers, DOIs, and author–year mentions, exactly as written. Nothing is completed or inferred. |
| `search_text` | One searchable string concatenating name, namespace, statement, docstring, module, topic, aliases, citation texts, and authors. |
| `dependencies` | Intra-library declaration names referenced in the statement and proof body (resolution rules and limits below). |

`example` declarations are counted in `counts.json`
(`examples_not_recorded`) but not recorded: they have no name to file an
encyclopedia entry under.

### `data/modules.json`

One record per module, including the root `GppVerify` module (flagged
`"root": true`, with its import list): module name, file, imports,
declaration count, proved/stub/open/definition/axiom/sorry counts for the
module, topic, file-header authors and the verbatim header lines they were
read from, notation declarations (`notation`/`infix`/`prefix`/… with line
and text), and citation hints from the file header.

### `data/counts.json`

The pinned commit and every generated total: headline modules / proved /
stubs / axioms under the counting rule below; sorries, admits, and
`native_decide` occurrences with locations; declarations by kind and by
status; provenance-label coverage; explanation, authors, citation, alias,
notation, and blueprint-reference coverage; dependency and import edge
totals; ambiguous-reference statistics; the reconciliation between the
broader extraction and the gate counting rule; and the published-count
validation, surface by surface.

### `data/graph.json`

Nodes for every module (external imports included and flagged
`"external": true`) and every declaration (with kind, status, topic, and
provenance label), and edges of two types: `import` (module to module) and
`dependency` (declaration to declaration). Node ids are prefixed
`module:` / `decl:` so a module and a declaration sharing a name cannot
collide.

## Counting rules

The headline counts follow the repository's own published-count rule, so the
encyclopedia, the landing page, and the README of GPPVerify agree by
construction rather than by coincidence:

- **Modules** are the `.lean` files under `GppVerify/`. The root
  `GppVerify.lean` is recorded as a module but not counted in the headline
  number, matching the published rule; `modules_including_root` states both.
- **Proved** and **stubs** replicate `check_landing_claims.file_counts` and
  `check_stub_naming.declarations`/`STUB` from the pinned tree exactly: a
  declaration chunk begins at column 0 with a declaration keyword or `@[`,
  only chunks beginning `theorem`/`lemma` with an ASCII name are counted,
  and a counted declaration is a stub when its flattened text matches the
  gate's stub pattern — conclusion `True` under any binders, proved by a
  trivial-equivalent proof — and proved otherwise.
- **Axioms** replicate the gate rule: lines beginning `axiom` in
  comment-stripped source.
- **Sorries** (and `admit` / `native_decide`) are whole-word occurrences in
  comment-stripped source, with file and line for each.

The encyclopedia extraction itself is broader than the gate parser: it also
records attribute-prefixed, `private`-prefixed, indented, and
Unicode-initial-name theorems and lemmas, which the gate rule does not
count. `counts.json` reconciles the two exactly
(`reconciliation_extracted_vs_gate`): how many theorem/lemma declarations
appear only in the extraction, the reason for each category, samples, and
confirmation of whether any gate-counted declaration is missing from the
extraction. The stub sets are compared line by line the same way.

Validation parses the numbers stated at the pinned commit in `README.md`,
`llms.txt`, `CITATION.cff`, `index.html` (stat strip and `og:description`),
and `blueprint/src/web.tex`, and compares each against the gate-rule count
computed from the same tree. There is no `status.json` in the tree; it is
generated for the landing page by `scripts/landing_status.py`, which is
fetched and listed among the validation files when present. The per-surface
result is printed on every run and stored in `counts.json` under
`published_validation`.

## Status and provenance rules

Status is assigned mechanically:

- `stub` — the declaration text matches the gate stub pattern above.
- `open` — an `open_`-named `def`/`abbrev` whose statement is a `Prop`: a
  named open proposition. An `open_`-named theorem with a real statement is
  `proved`; the naming alone does not make a proved result open, and such
  declarations are counted separately in `counts.json`
  (`open_named_not_stub_pattern`).
- `proved` — any other theorem or lemma.
- `definition` — every other kind.

Provenance is deliberately conservative. The extractor never claims a result
is novel, GPP-native, or imported on mechanical evidence:

- definitions and constructions: `definition/construction`
- stubs: `stub`
- named open propositions: `conjecture/named open proposition`
- proved theorems and lemmas: `unclassified — audit pending`
- axioms: `unknown`

Upgrading a label — in particular to a GPP-native novel result or to a cited
external result — is an audit decision made by a person or a reviewing seat,
recorded downstream of this extraction, never inferred here. Coverage of
each label is reported in `counts.json` under `provenance_label_counts`.

Authors are read from `Copyright` / `Authors:` lines in the file's header
comment block only, kept verbatim (including parenthetical credits), with
the source lines preserved in `modules.json` as `header_lines`. Files whose
headers name no author yield an empty list; authorship is not inferred from
commit history or anywhere else.

## Parser limits

Stated exactly, so downstream work knows what the data does not say:

- This is a source parser, not the Lean elaborator. It does not typecheck,
  resolve names the way Lean does, or see declarations generated by macros,
  `deriving` handlers, or metaprograms. Structure projections, inductive
  constructors, and generated equation lemmas do not appear as records.
- Declaration detection is line-anchored. A declaration written after other
  code on the same line, or produced inside a `mutual` block in a shape the
  line patterns do not match, can be missed. Attribute lists spanning
  multiple lines before a declaration are handled for docstring attachment
  only when each attribute line begins with `@[`.
- Namespace tracking follows `namespace` / `section` / `end` lines. A file
  that opens a namespace inside a term or closes one with a shape other
  than a bare `end` line can produce a wrong full name.
- Statement boundaries are found by bracket depth and the first top-level
  `:=` / `where` / pattern bar. A `:=` or `where` inside a string literal in
  a signature, or a default argument containing one at top level, can end
  the statement early.
- Stub detection applies the gate pattern to the whole declaration chunk,
  exactly as the gate does. A proved theorem whose proof contains a
  `have : True := trivial` step matches the pattern and is classified as a
  stub by both the gate and this extractor; the classification is faithful
  to the published rule, not a semantic judgment.
- Dependencies are name references, not elaborated dependencies. A reference
  is recorded when a token in the statement or proof body equals a full
  declaration name, or equals the last component of exactly one declaration
  name. Consequences, all recorded rather than hidden:
  - a last component shared by several declarations is ambiguous: the
    reference is dropped and counted in `ambiguous_reference_tokens`, with
    the most frequent ambiguous names listed in `counts.json`;
  - a partially qualified reference (`Bar.baz` for `Foo.Bar.baz`) is not
    resolved;
  - a local variable or field projection that happens to share a unique
    declaration's last component produces a false dependency;
  - references through notation, coercions, typeclass inference, or
    `simp` lemma sets do not appear unless the name is written.
- Citation hints are pattern matches (arXiv, DOI, author–year) over the
  docstring and declaration text. A citation in any other shape — a bracket
  key, a bare surname, a reference list in a module header comment beyond
  the header block — is missed, and an author–year-shaped phrase that is
  not a citation is recorded as a hint. Hints are evidence to audit, not
  bibliography entries.
- Blueprint references resolve by full name, or by last component when that
  is unique; unresolved references are counted in `counts.json`
  (`blueprint.lean_refs` against `lean_refs_matched_to_declaration`) and
  attached to nothing.
- Author strings are verbatim header text. The same person credited with
  different parentheticals appears as different strings; normalizing them
  is downstream work, and the verbatim lines are kept so it can be audited.
- Comment stripping preserves string literals, so a declaration keyword at
  the start of a line inside a multi-line string can be misread as a
  declaration. No such case is known in the current tree; the reconciliation
  against the gate rule would surface it as an unexplained extra.

## Files

- `extract.py` — the pipeline. Standard library only.
- `cache/` — blob cache keyed by git blob SHA, plus `latest.json`, the
  pinned-commit manifest `--offline` reads. Safe to delete; the next online
  run refetches.
- `data/` — the four generated JSON outputs described above.
