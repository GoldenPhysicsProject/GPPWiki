#!/usr/bin/env python3
"""Build the Android app's bundled data from the generated entries.

The full entries monolith is over 50 MB, which is too large to bundle
as it stands. This script writes the same records in the shape the app
parses, with the fields the app does not read removed: the producer
search_text is truncated to 400 characters, blueprint references are
dropped, and dependencies and dependents become slug lists. The result
is roughly 32 MB of JSON that compresses to under 3 MB in the APK,
because Android compresses assets by default. Parsing still loads
every entry at startup, so the first compile must check startup time
and memory on a real device; if that fails, the next step is the
split-by-topic layout the website uses, loaded on demand.

Writes entries.json, modules.json, coverage.json, and graph.json into
app/src/main/assets/data/. The graph edges are the declaration-level
dependencies, in the {from, to} shape the app reads.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ANDROID = Path(__file__).resolve().parent.parent
ROOT = ANDROID.parent
DEST = ANDROID / "app" / "src" / "main" / "assets" / "data"


def load_entries() -> list:
    """Entries from the monolith when present, else assembled from the
    topic-split files the repository carries under data/ (the layout CI
    builds from, since the monolith is regenerable and not committed)."""
    entries_path = ROOT / "entries" / "data" / "entries.json"
    if entries_path.exists():
        return json.loads(entries_path.read_text())
    entries = []
    for data_dir in (ROOT / "data", ROOT / "site" / "data"):
        for path in sorted(data_dir.glob("entries-*.json")):
            payload = json.loads(path.read_text())
            entries.extend(payload["entries"] if isinstance(payload, dict)
                           else payload)
        if entries:
            return entries
    return entries


def main() -> int:
    modules_path = ROOT / "entries" / "data" / "module-entries.json"
    coverage_path = ROOT / "entries" / "data" / "coverage.json"
    for path in (modules_path, coverage_path):
        if not path.exists():
            print(f"missing {path}; generate entries first", file=sys.stderr)
            return 1
    entries = load_entries()
    if not entries:
        print("no entries found; generate entries first", file=sys.stderr)
        return 1
    modules = json.loads(modules_path.read_text())
    coverage = json.loads(coverage_path.read_text())
    pinned = coverage["pinned_commit"]
    DEST.mkdir(parents=True, exist_ok=True)

    slim = []
    edges = []
    for entry in entries:
        record = {k: v for k, v in entry.items() if k not in (
            "search_text", "blueprint_refs", "id", "url", "namespace",
            "module_slug", "file", "line")}
        record["dependencies"] = [
            d["slug"] if isinstance(d, dict) else d
            for d in entry.get("dependencies", [])
            if not isinstance(d, dict) or d.get("resolved")]
        record["dependents"] = [
            d["slug"] if isinstance(d, dict) else d
            for d in entry.get("dependents", [])]
        record["search_text"] = (entry.get("search_text") or "")[:400]
        record["pinned_commit"] = pinned
        # The app renders explanation plus what-it-is/what-it-does slots.
        record["what_it_is"] = entry.get("explanation") or ""
        record["what_it_does"] = entry.get("why_it_matters") or ""
        slim.append(record)
        edges.extend({"from": entry["slug"], "to": slug}
                     for slug in record["dependencies"])
    (DEST / "entries.json").write_text(json.dumps(
        slim, ensure_ascii=False, separators=(",", ":")))

    module_records = [{
        "module": m["module"], "topic": m["topic"],
        "entry_count": m["declaration_count"], "proved": m["proved_count"],
        "stub": m["stub_count"], "open": m["open_count"],
        "slugs": m["declaration_slugs"], "figures": m.get("figures", []),
    } for m in modules]
    (DEST / "modules.json").write_text(json.dumps(
        module_records, ensure_ascii=False, separators=(",", ":")))

    totals = coverage["totals"]
    android_coverage = {
        "generated_from": f"GPPVerify@{pinned}",
        "pinned_commit": pinned,
        "total_entries": totals["declarations"],
        "total_modules": totals["modules"],
        "proved": totals["proved"], "stub": totals["stubs"],
        "open": totals["open"], "definitions": totals["definitions"],
        "entry_states": totals["entry_states"],
        "by_topic": [{
            "topic": topic, "total": values["declarations"],
            "proved": values["proved"], "stub": values["stubs"],
            "open": values["open"],
        } for topic, values in sorted(coverage["per_topic"].items())],
    }
    (DEST / "coverage.json").write_text(json.dumps(
        android_coverage, ensure_ascii=False, indent=1))
    (DEST / "graph.json").write_text(json.dumps(
        {"pinned_commit": pinned, "edges": edges},
        ensure_ascii=False, separators=(",", ":")))

    for path in sorted(DEST.iterdir()):
        print(f"{path.name}: {path.stat().st_size} bytes")
    print(f"entries {len(slim)}, modules {len(module_records)}, "
          f"edges {len(edges)}, pinned {pinned}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
