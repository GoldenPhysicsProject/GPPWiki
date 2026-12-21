#!/usr/bin/env python3
"""Tests for generate_entries.py: slug collisions and the
provenance/citation/search schema.

Run: python3 -m unittest test_generate_entries -v   (from entries/)
Uses only the fixture input; outputs go to a temp directory.
"""
import copy
import hashlib
import json
import shutil
import tempfile
import unittest
from pathlib import Path

import generate_entries as ge

HERE = Path(__file__).resolve().parent
FIXTURE = HERE / "fixture"


class FixtureGeneration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="gppwiki-entries-test-"))
        cls.coverage = ge.generate(
            FIXTURE, cls.tmp / "out", FIXTURE / "prose", None)
        cls.entries = json.loads((cls.tmp / "out/entries.json").read_text())
        cls.modules = json.loads(
            (cls.tmp / "out/module-entries.json").read_text())
        cls.by_slug = {e["slug"]: e for e in cls.entries}

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_every_entry_has_search_and_provenance_fields(self):
        for entry in self.entries + self.modules:
            self.assertEqual(entry["id"], entry["slug"])
            self.assertIn(entry["provenance_label"], ge.PROVENANCE_LABELS)
            self.assertTrue(entry["provenance_note"])
            self.assertTrue(entry["search_text"])
            for field in ("aliases", "authors", "citations", "figures"):
                self.assertIsInstance(entry[field], list)
        for entry in self.entries:
            self.assertEqual(entry["url"], f"article.html?slug={entry['slug']}")
            for needle in (entry["name"], entry["namespace"],
                           entry["statement"], entry["module"],
                           entry["topic"], entry["provenance_label"]):
                # search_text whitespace is collapsed
                self.assertIn(" ".join(needle.split()), entry["search_text"])

    def test_fixture_slugs_are_unique_in_each_namespace(self):
        for records in (self.entries, self.modules):
            slugs = [r["slug"] for r in records]
            self.assertEqual(len(slugs), len(set(slugs)))

    def test_conservative_defaults_never_auto_novel(self):
        totals = self.coverage["totals"]["provenance_labels"]
        self.assertEqual(totals["gpp-native-novel"], 0)
        for entry in self.entries:
            if entry["status"] == "stub":
                self.assertEqual(entry["provenance_label"], "stub")
            elif entry["status"] == "open":
                self.assertEqual(entry["provenance_label"], "conjecture-open")
            elif entry["status"] == "definition":
                self.assertEqual(
                    entry["provenance_label"], "definition-construction")
            elif not entry["citations"]:
                # Proved with no prose-supplied label: the note states
                # the entry's place in GPPVerify positively (canon
                # 2026-12-21), with no not-claimed litany.
                self.assertEqual(
                    entry["provenance_label"], "unclassified-audit-pending")
                self.assertIn("is part of GPPVerify", entry["provenance_note"])
                self.assertNotIn("no claim", entry["provenance_note"])
                self.assertNotIn("unknown", entry["provenance_note"])

    def test_fixture_prose_citations_aliases_provenance(self):
        fixed = self.by_slug["gpp-verify-shadow-fixed-line-iff"]
        self.assertEqual(fixed["provenance_label"], "gpp-formalization-known")
        self.assertIn("critical line fixed as a set", fixed["aliases"])
        self.assertIn("critical line fixed as a set", fixed["search_text"])
        self.assertEqual(fixed["citations"][0]["relation"], "gpp-paper")
        euler = self.by_slug["gpp-verify-primes-euler-product-ne-zero"]
        self.assertEqual(euler["provenance_label"], "classical-transcribed")
        self.assertEqual(euler["citations"][0]["relation"], "primary-source")
        totals = self.coverage["totals"]
        self.assertEqual(totals["citation_coverage"], {
            "entries_with_citations": 2, "entries_total": 12,
            "citations_total": 2, "fraction_with_citations": 0.166667})
        self.assertEqual(
            self.coverage["per_topic"]["Shadow"]["citation_coverage"]
            ["entries_with_citations"], 1)
        self.assertEqual(
            self.coverage["per_topic"]["Primes"]["provenance_labels"]["stub"], 1)

    def test_draft_and_audit_marker(self):
        draft = self.by_slug["gpp-verify-shadow-shadow-involution"]
        self.assertEqual(draft["entry_state"], "draft")
        self.assertIsNone(draft["audited_by"])
        fixed = self.by_slug["gpp-verify-shadow-fixed-line-iff"]
        self.assertEqual(fixed["entry_state"], "prose-complete")
        self.assertEqual(fixed["audited_by"], "Fixture Auditor")
        self.assertEqual(fixed["audit_date"], "2026-12-18")
        self.assertEqual(self.coverage["totals"]["entry_states"], {
            "generated": 9, "draft": 1, "prose-complete": 1, "audited": 1})

    def test_metadata_only_module_record_stays_generated(self):
        module = {m["slug"]: m for m in self.modules}[
            "gpp-verify-shadow-involution"]
        self.assertEqual(module["entry_state"], "generated")
        self.assertEqual(module["aliases"], ["shadow involution module"])
        self.assertEqual(module["url"],
                         "module.html?slug=gpp-verify-shadow-involution")


def _suffixed(base, name):
    suffix = hashlib.sha256(name.encode("utf-8")).hexdigest()[:6]
    return f"{base}--{suffix}"


class SlugCollisionTests(unittest.TestCase):
    """Base-slug collisions resolve with deterministic suffixes.

    Only the colliding declarations and modules receive the suffix that
    consists of two hyphens followed by the first six hexadecimal
    characters of the SHA-256 hash of the full name. Every non-colliding
    slug remains exactly the readable base slug.
    """

    def _generate(self, tmp):
        data = tmp / "data"
        data.mkdir()
        declarations = [
            {"name": "GppVerify.Shadow.fixedLine_iff", "kind": "theorem",
             "module": "GppVerify.FooBar", "file": "Shadow/FooBar.lean",
             "line": 10, "statement": "theorem fixedLine_iff : True",
             "docstring": None, "status": "proved",
             "dependencies": ["GppVerify.Shadow.fixed_line_iff"]},
            {"name": "GppVerify.Shadow.fixed_line_iff", "kind": "theorem",
             "module": "GppVerify.foo_bar", "file": "Shadow/foo_bar.lean",
             "line": 10, "statement": "theorem fixed_line_iff : True",
             "docstring": None, "status": "proved", "dependencies": []},
            {"name": "GppVerify.Shadow.uniqueName", "kind": "theorem",
             "module": "GppVerify.FooBar", "file": "Shadow/FooBar.lean",
             "line": 20, "statement": "theorem uniqueName : True",
             "docstring": None, "status": "proved",
             "dependencies": ["GppVerify.Shadow.fixedLine_iff",
                              "Mathlib.Data.Complex.Basic"]},
        ]
        modules = [
            {"module": "GppVerify.FooBar", "file": "Shadow/FooBar.lean",
             "imports": ["GppVerify.foo_bar", "Mathlib.Data.Complex.Basic"],
             "declaration_count": 2, "proved_count": 2, "stub_count": 0},
            {"module": "GppVerify.foo_bar", "file": "Shadow/foo_bar.lean",
             "imports": [], "declaration_count": 1, "proved_count": 1,
             "stub_count": 0},
        ]
        (data / "declarations.json").write_text(json.dumps(declarations))
        (data / "modules.json").write_text(json.dumps(modules))
        (data / "counts.json").write_text(json.dumps({
            "pinned_commit": "fixture000000000000000000000000000000000",
            "modules": 2, "declarations": 3, "proved": 3, "stubs": 0,
            "axioms": 0, "sorries": 0}))
        prose = tmp / "prose"
        prose.mkdir()
        colliding_slug = _suffixed(
            "gpp-verify-shadow-fixed-line-iff",
            "GppVerify.Shadow.fixedLine_iff")
        (prose / "shadow.json").write_text(json.dumps(
            {colliding_slug: {"aliases": ["colliding entry"]}}))
        coverage = ge.generate(data, tmp / "out", prose, None)
        entries = json.loads((tmp / "out/entries.json").read_text())
        module_entries = json.loads(
            (tmp / "out/module-entries.json").read_text())
        return coverage, entries, module_entries

    def test_collisions_resolve_with_suffixes_and_stay_unique(self):
        tmp = Path(tempfile.mkdtemp(prefix="gppwiki-entries-collision-"))
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        coverage, entries, modules = self._generate(tmp)
        by_name = {e["name"]: e for e in entries}
        base = "gpp-verify-shadow-fixed-line-iff"
        for name in ("GppVerify.Shadow.fixedLine_iff",
                     "GppVerify.Shadow.fixed_line_iff"):
            entry = by_name[name]
            self.assertEqual(entry["slug"], _suffixed(base, name))
            self.assertEqual(entry["id"], entry["slug"])
            self.assertEqual(entry["url"],
                             f"article.html?slug={entry['slug']}")
        # The non-colliding declaration keeps its readable base slug.
        self.assertEqual(by_name["GppVerify.Shadow.uniqueName"]["slug"],
                         "gpp-verify-shadow-unique-name")
        # Uniqueness holds in both namespaces after suffixing.
        for records in (entries, modules):
            slugs = [r["slug"] for r in records]
            self.assertEqual(len(slugs), len(set(slugs)))
        # Cross-references use the final suffixed slugs.
        fixed = by_name["GppVerify.Shadow.fixedLine_iff"]
        other = by_name["GppVerify.Shadow.fixed_line_iff"]
        unique = by_name["GppVerify.Shadow.uniqueName"]
        self.assertEqual(fixed["dependencies"][0]["slug"], other["slug"])
        self.assertEqual(other["dependents"][0]["slug"], fixed["slug"])
        deps = {d["name"]: d for d in unique["dependencies"]}
        self.assertEqual(deps[fixed["name"]]["slug"], fixed["slug"])
        self.assertFalse(deps["Mathlib.Data.Complex.Basic"]["resolved"])
        self.assertEqual(deps["Mathlib.Data.Complex.Basic"]["slug"],
                         "mathlib-data-complex-basic")
        # Prose is keyed by the final suffixed slug.
        self.assertEqual(fixed["aliases"], ["colliding entry"])
        # Modules follow the same rule in their own namespace.
        module_by_name = {m["module"]: m for m in modules}
        for module in ("GppVerify.FooBar", "GppVerify.foo_bar"):
            self.assertEqual(module_by_name[module]["slug"],
                             _suffixed("gpp-verify-foo-bar", module))
        self.assertEqual(fixed["module_slug"],
                         module_by_name["GppVerify.FooBar"]["slug"])
        self.assertEqual(other["module_slug"],
                         module_by_name["GppVerify.foo_bar"]["slug"])
        imports = {i["module"]: i
                   for i in module_by_name["GppVerify.FooBar"]["imports"]}
        self.assertEqual(imports["GppVerify.foo_bar"]["slug"],
                         module_by_name["GppVerify.foo_bar"]["slug"])
        self.assertTrue(imports["GppVerify.foo_bar"]["resolved"])
        self.assertFalse(imports["Mathlib.Data.Complex.Basic"]["resolved"])
        self.assertIn(fixed["slug"],
                      module_by_name["GppVerify.FooBar"]["declaration_slugs"])
        # The coverage warnings state the resolution in complete sentences.
        warnings = " ".join(coverage["warnings"])
        self.assertIn("1 declaration base-slug collision group affecting "
                      "2 declarations.", warnings)
        self.assertIn("1 module base-slug collision group affecting "
                      "2 modules.", warnings)

    def test_assign_slugs_is_stable_and_suffix_drops_without_partner(self):
        names = ["GppVerify.Shadow.fixedLine_iff",
                 "GppVerify.Shadow.fixed_line_iff",
                 "GppVerify.Shadow.uniqueName"]
        first = ge.assign_slugs(names)
        self.assertEqual(first, ge.assign_slugs(list(reversed(names))))
        self.assertEqual(first["GppVerify.Shadow.uniqueName"],
                         "gpp-verify-shadow-unique-name")
        # Accepted consequence recorded in the README: when the collision
        # partner is removed, the survivor returns to the base slug.
        alone = ge.assign_slugs(["GppVerify.Shadow.fixedLine_iff"])
        self.assertEqual(alone["GppVerify.Shadow.fixedLine_iff"],
                         "gpp-verify-shadow-fixed-line-iff")


class NegativeTests(unittest.TestCase):
    def _prose_dir(self, record):
        tmp = Path(tempfile.mkdtemp(prefix="gppwiki-entries-neg-"))
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        prose = tmp / "prose"
        prose.mkdir()
        (prose / "shadow.json").write_text(json.dumps(
            {"gpp-verify-shadow-fixed-line-iff": record}))
        return tmp, prose

    def test_bad_provenance_label_is_fatal_and_writes_nothing(self):
        tmp, prose = self._prose_dir({"provenance_label": "totally-novel"})
        with self.assertRaises(ge.EntryError) as ctx:
            ge.generate(FIXTURE, tmp / "out", prose, None)
        self.assertIn("provenance_label 'totally-novel'", str(ctx.exception))
        self.assertFalse((tmp / "out/entries.json").exists())

    def test_prose_complete_without_audit_marker_is_fatal(self):
        record = {"entry_state": "prose-complete",
                  "explanation": "E.", "why_it_matters": "W."}
        tmp, prose = self._prose_dir(record)
        with self.assertRaises(ge.EntryError) as ctx:
            ge.generate(FIXTURE, tmp / "out", prose, None)
        self.assertIn("no audit marker", str(ctx.exception))
        self.assertFalse((tmp / "out/entries.json").exists())
        # Same prose with no state claimed infers draft, not complete.
        tmp, prose = self._prose_dir(
            {"explanation": "E.", "why_it_matters": "W."})
        ge.generate(FIXTURE, tmp / "out", prose, None)
        entries = json.loads((tmp / "out/entries.json").read_text())
        entry = {e["slug"]: e for e in entries}[
            "gpp-verify-shadow-fixed-line-iff"]
        self.assertEqual(entry["entry_state"], "draft")

    def test_extraction_display_labels_and_citation_shapes(self):
        self.assertEqual(
            ge._validate_provenance_label(
                "unclassified \u2014 audit pending", "t"),
            "unclassified-audit-pending")
        self.assertEqual(
            ge._validate_provenance_label("definition/construction", "t"),
            "definition-construction")
        cits = ge._validate_citations(
            [{"type": "arxiv", "text": "arXiv:1705.01027"},
             {"type": "author_year", "text": "Tate (1950)"}], "t")
        self.assertEqual(cits[0]["arxiv"], "1705.01027")
        self.assertIsNone(cits[0]["title"])  # never invented
        self.assertEqual(cits[1]["authors"], ["Tate"])
        self.assertEqual(cits[1]["year"], 1950)

    def test_bad_citation_relation_and_shape_are_fatal(self):
        for citations in (
                [{"title": "X", "relation": "cited-in-passing"}],
                [{"authors": [], "relation": "primary-source"}],
                [{"title": "X", "relation": "primary-source", "isbn": "1"}],
                "not-a-list"):
            tmp, prose = self._prose_dir({"citations": copy.deepcopy(citations)})
            with self.assertRaises(ge.EntryError):
                ge.generate(FIXTURE, tmp / "out", prose, None)

    def test_figures_passthrough_and_coverage(self):
        figure = {
            "id": "fixture-shadow-strip",
            "kind": "diagram",
            "title": "The shadow involution",
            "caption": "The shadow map pairs each point with its shadow. "
                       "This is an exact coordinate diagram.",
            "alt_text": "Diagram of the shadow pairing across the fixed "
                        "line.",
            "src": "assets/figures/fixture-shadow-strip.svg",
            "source": "figures/make_figures.py",
            "pinned_commit": "fixture000000000000000000000000000000000",
            "data_basis": "Coordinate algebra for the shadow map.",
            "label": "exact coordinate diagram",
        }
        tmp, prose = self._prose_dir({"figures": [figure]})
        coverage = ge.generate(FIXTURE, tmp / "out", prose, None)
        entries = json.loads((tmp / "out/entries.json").read_text())
        entry = {e["slug"]: e for e in entries}[
            "gpp-verify-shadow-fixed-line-iff"]
        self.assertEqual(entry["figures"], [figure])
        # A figures-only record is metadata: it upgrades no entry state.
        self.assertEqual(entry["entry_state"], "generated")
        self.assertIn("exact coordinate diagram", entry["search_text"])
        self.assertEqual(coverage["totals"]["figure_coverage"], {
            "entries_with_figures": 1, "figures_total": 1,
            "modules_with_figures": 0, "module_figures_total": 0})
        for other in entries:
            if other["slug"] != entry["slug"]:
                self.assertEqual(other["figures"], [])

    def test_bad_figures_are_fatal_and_write_nothing(self):
        base = {
            "id": "fixture-figure", "kind": "diagram", "title": "T",
            "caption": "A complete sentence.",
            "alt_text": "A description of the figure.",
            "src": "assets/figures/fixture-figure.svg",
            "source": "figures/make_figures.py",
            "pinned_commit": "fixture000000000000000000000000000000000",
            "data_basis": "Coordinate algebra.",
        }
        bad_variants = []
        for change in ({"kind": "simulation"},
                       {"caption": "a fragment without punctuation"},
                       {"src": "../escape.svg"},
                       {"src": "https://example.invalid/figure.svg"},
                       {"unknown_field": "x"}):
            variant = dict(base)
            variant.update(change)
            bad_variants.append([variant])
        missing_alt = dict(base)
        del missing_alt["alt_text"]
        bad_variants.append([missing_alt])
        bad_variants.append([base, dict(base)])  # duplicate id
        bad_variants.append("not-a-list")
        for figures in bad_variants:
            tmp, prose = self._prose_dir(
                {"figures": copy.deepcopy(figures)})
            with self.assertRaises(ge.EntryError):
                ge.generate(FIXTURE, tmp / "out", prose, None)
            self.assertFalse((tmp / "out/entries.json").exists())


if __name__ == "__main__":
    unittest.main()
