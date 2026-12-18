#!/usr/bin/env python3
"""Build the site's split real data from entries/data/.

The full entry set is tens of megabytes, so the site does not load one
monolith. This script writes, into data/ at the repository root:

  index.json             manifest: pinned commit, counts, topic files
  entries-<topic>.json   full entry records for one topic (search_text
                         dropped; the search index carries the truncated
                         form, and an article page loads only its topic)
  search-index.json      one slim record per entry: slug, name, title,
                         module, topic, status, provenance, kind,
                         entry_state, aliases, authors, and search_text
                         truncated to 600 characters
  module-entries.json    module records with search_text truncated and
                         blueprint references reduced to a count
  coverage.json          the generator coverage, unchanged
  graph.json             the module-level dependency graph (nodes are
                         modules, edges are imports); the declaration
                         graph is read on demand from each entry's
                         dependencies and dependents
  concepts.json          concept articles with related-entry slugs
                         resolved against the real entry set

Counts state both readings exactly. The encyclopedia holds every
extracted declaration and module, including the root module, while the
published GPPVerify headline counts modules excluding the root and
proved declarations by the gate rule. The manifest records both, with
the reconciliation, so no surface has to choose silently.

Run from anywhere:  python3 scripts/build-split-data.py
"""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path

_SCRIPT_DIR = Path(__file__).resolve().parent
# Repository layout: scripts/ sits at the root beside entries/. Build layout:
# site/scripts/ sits one level deeper, with the site under site/.
ROOT = _SCRIPT_DIR.parent if (_SCRIPT_DIR.parent / "entries").exists() else _SCRIPT_DIR.parent.parent
SITE = ROOT if (ROOT / "index.html").exists() and not (ROOT / "site").exists() else ROOT / "site"
PINNED = "29eb87b7d2e2f1931d46c6b279c9b4328ed4726e"
SEARCH_TEXT_LIMIT = 400

CONCEPTS = [
    {
        "slug": "s-equals-delta",
        "title": "s = Δ",
        "aliases": ["the identification", "s equals delta"],
        "authors": ["Daniel Toupin"],
        "summary": "Riemann's s is the shadow parameter Δ at d = 1. The identity is not conditional; the current derivation and package are incomplete.",
        "page": "concepts/s-equals-delta.html",
        "related_names": ["GppShadowTheory.riemannHypothesis_of_s_eq_delta",
                          "GppShadowTheory.ShadowTheory.principalSeries_of_shadowTheory"],
        "figure_ids": ["shadow-involution-strip",
                       "dependency-riemann-hypothesis-of-s-eq-delta"],
    },
    {
        "slug": "shadow-involution-and-disk",
        "title": "The shadow involution and the disk",
        "aliases": ["shadow map", "disk coordinate", "unit circle",
                    "anti-origin", "minus zero", "-0", "second origin",
                    "four hemispheres", "two spheres"],
        "authors": ["Daniel Toupin"],
        "summary": "The shadow involution at d = 1 is Δ ↦ 1 − Δ, and it fixes the line Re Δ = 1/2 as a set, sending 1/2 + it to 1/2 − it. In the coordinate w = s/(1−s), the critical line is the unit circle, the origin s = 0 is the centre, and the anti-origin reading s = ∞, written −0, is the point w = −1.",
        "page": "concepts/shadow-involution-and-disk.html",
        "related_names": ["GppConformalShadow.shadow_shadow",
                          "GppCayleyShadowAdjointBridge.beta_shadow_eq_inv",
                          "GppRiemannCayleyUnitarityBoundary.cayley_eq_one_iff"],
        "figure_ids": ["disk-coordinate", "shadow-involution-strip",
                       "four-hemispheres-two-spheres"],
    },
    {
        "slug": "e-corr-and-sewing",
        "title": "e_corr and the sewing identity",
        "aliases": ["sewing correction", "e_corr"],
        "authors": ["Daniel Toupin"],
        "summary": "The sewing correction e_corr is the quantity whose operator weight must be derived for the identification package, and the constant-weight ansatz is falsified by the recorded selector ratios.",
        "page": "concepts/e-corr-and-sewing.html",
        "related_names": [
            "GppConstantWeightObstruction.no_constant_weight_of_ratio_separation",
            "GppEcorrNoConstant.no_constant_celestial_weight"],
        "figure_ids": ["e-corr-constant-weight-ratios"],
    },
    {
        "slug": "blueprint-and-canon",
        "title": "The blueprint and the canon",
        "aliases": ["canon", "provenance labels"],
        "authors": ["Daniel Toupin"],
        "summary": "The blueprint is the curated narrative layer, and this encyclopedia is the reference layer beneath it. Every entry claims only what its statement proves, and every provenance label states where the result comes from.",
        "page": "concepts/blueprint-and-canon.html",
        "related_names": ["GppShadowTheory.riemannHypothesis_of_s_eq_delta"],
        "figure_ids": ["counts-by-topic"],
    },
]


def load_figures() -> dict:
    manifest = ROOT / "figures" / "figures.json"
    out = {}
    if manifest.exists():
        for fig in json.loads(manifest.read_text())["figures"]:
            fig = dict(fig)
            fig["src"] = "assets/figures/" + Path(fig["src"]).name
            out[fig["id"]] = fig
    return out


def main() -> int:
    entries = json.loads((ROOT / "entries" / "data" / "entries.json").read_text())
    modules = json.loads(
        (ROOT / "entries" / "data" / "module-entries.json").read_text())
    coverage = json.loads((ROOT / "entries" / "data" / "coverage.json").read_text())
    counts = json.loads((ROOT / "extraction" / "data" / "counts.json").read_text())
    assert coverage["pinned_commit"] == PINNED
    figures = load_figures()
    by_name = {e["name"]: e for e in entries}

    data_dir = SITE / "data"
    data_dir.mkdir(exist_ok=True)
    for old in data_dir.glob("entries*.json"):
        old.unlink()

    by_topic: dict[str, list] = defaultdict(list)
    for entry in entries:
        record = {k: v for k, v in entry.items() if k != "search_text"}
        record["pinned_commit"] = PINNED
        by_topic[entry["topic"]].append(record)

    topics = []
    for topic in sorted(by_topic):
        filename = f"entries-{topic}.json"
        payload = {"pinned_commit": PINNED, "topic": topic,
                   "entries": by_topic[topic]}
        (data_dir / filename).write_text(
            json.dumps(payload, ensure_ascii=False, separators=(",", ":")))
        topics.append({"name": topic, "file": filename,
                       "entries": len(by_topic[topic])})

    search_index = [{
        "slug": e["slug"], "name": e["name"], "title": e["title"],
        "module": e["module"], "topic": e["topic"], "status": e["status"],
        "provenance_label": e["provenance_label"], "kind": e["kind"],
        "entry_state": e["entry_state"], "aliases": e["aliases"],
        "authors": e["authors"],
        "search_text": " ".join(
            [e["title"], e["name"], " ".join(e["aliases"]),
             " ".join(e["authors"]), e["module"], e["topic"], e["status"],
             e["provenance_label"], e["explanation"] or "",
             e["why_it_matters"] or "",
             (e["docstring"] or "")[:160],
             " ".join(c.get("title") or "" for c in e["citations"])]
        )[:SEARCH_TEXT_LIMIT],
    } for e in entries]
    (data_dir / "search-index.json").write_text(json.dumps(
        {"pinned_commit": PINNED, "entries": search_index},
        ensure_ascii=False, separators=(",", ":")))

    slim_modules = []
    for module in modules:
        record = {k: v for k, v in module.items()
                  if k not in ("search_text", "blueprint_refs")}
        record["search_text"] = module["search_text"][:200]
        record["imports"] = [i["module"] for i in module["imports"]
                             if i["resolved"]]
        record["blueprint_ref_count"] = len(module.get("blueprint_refs") or [])
        record["name"] = module["module"]
        record["entries"] = module["declaration_slugs"]
        record["pinned_commit"] = PINNED
        slim_modules.append(record)
    (data_dir / "module-entries.json").write_text(json.dumps(
        {"pinned_commit": PINNED, "modules": slim_modules},
        ensure_ascii=False, separators=(",", ":")))

    (data_dir / "coverage.json").write_text(
        json.dumps(coverage, ensure_ascii=False, indent=1))

    module_slug = {m["module"]: m["slug"] for m in modules}
    nodes = [{
        "slug": m["slug"], "name": m["module"], "title": m["module"],
        "module": m["module"], "topic": m["topic"], "kind": "module",
        "status": "", "provenance_label": m["provenance_label"],
        "entries": m["declaration_count"], "proved": m["proved_count"],
        "stubs": m["stub_count"],
    } for m in modules]
    edges, seen = [], set()
    for module in modules:
        for imp in module["imports"]:
            if imp["resolved"] and imp["module"] != module["module"]:
                key = (module_slug[imp["module"]], module["slug"])
                if key not in seen:
                    seen.add(key)
                    edges.append({"source": key[0], "target": key[1]})
    (data_dir / "graph.json").write_text(json.dumps(
        {"pinned_commit": PINNED, "level": "module",
         "note": "Nodes are modules and edges are imports, pointing from "
                 "the imported module to the importing module. The "
                 "declaration-level graph is read on demand from each "
                 "entry's dependencies and dependents.",
         "nodes": nodes, "edges": edges},
        ensure_ascii=False, separators=(",", ":")))

    concepts = []
    for concept in CONCEPTS:
        record = {k: v for k, v in concept.items()
                  if k not in ("related_names", "figure_ids")}
        record["related"] = [by_name[n]["slug"] for n in concept["related_names"]
                             if n in by_name]
        record["figures"] = [figures[f] for f in concept["figure_ids"]
                             if f in figures]
        concepts.append(record)
    (data_dir / "concepts.json").write_text(json.dumps(
        {"pinned_commit": PINNED, "sample": False, "concepts": concepts},
        ensure_ascii=False, indent=1))

    totals = coverage["totals"]
    manifest = {
        "pinned_commit": PINNED,
        "sample": False,
        "counts": {
            "modules": totals["modules"],
            "entries": totals["declarations"],
            "proved": totals["proved"],
            "stub": totals["stubs"],
            "open": totals["open"],
            "definitions": totals["definitions"],
            "topics": len(topics),
        },
        "headline_counts": {
            "modules": counts["modules"],
            "proved": counts["proved"],
            "stubs": counts["stubs"],
            "axioms": counts["axioms"],
            "note": "The published GPPVerify headline counts modules "
                    "excluding the root module and proved declarations by "
                    "the gate rule. The encyclopedia counts every "
                    "extracted module including the root, and every "
                    "extracted proved declaration, which includes 323 "
                    "theorems and lemmas that the gate rule does not count "
                    "because they are attribute-prefixed, indented, "
                    "private, or Unicode-initial.",
        },
        "entry_states": totals["entry_states"],
        "provenance_labels": totals["provenance_labels"],
        "citation_coverage": totals["citation_coverage"],
        "topics": topics,
        "files": {
            "search_index": "search-index.json",
            "modules": "module-entries.json",
            "coverage": "coverage.json",
            "graph": "graph.json",
            "concepts": "concepts.json",
        },
    }
    (data_dir / "index.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=1))

    for path in sorted(data_dir.iterdir()):
        print(f"{path.name}: {path.stat().st_size} bytes")
    print("topics:", len(topics), "entries:", len(entries),
          "modules:", len(modules), "graph edges:", len(edges))
    print("entry states:", Counter(e["entry_state"] for e in entries))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
