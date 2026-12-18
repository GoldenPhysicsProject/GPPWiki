#!/usr/bin/env bash
# Swap real generated GPPWiki data into data/ (the runtime location).
# Usage:
#   scripts/swap-in-real-data.sh [extraction-data-dir] [entries-data-dir]
# Defaults match the parallel-lane layout:
#   extraction: ~/workspace/gppwiki-build/extraction/data
#   entries:    ~/workspace/gppwiki-build/entries/data
# Copies whichever of the known files exist; never deletes sample-data/.
set -euo pipefail
SITE="$(cd "$(dirname "$0")/.." && pwd)"
EXTRACTION="${1:-$HOME/workspace/gppwiki-build/extraction/data}"
ENTRIES="${2:-$HOME/workspace/gppwiki-build/entries/data}"
mkdir -p "$SITE/data"
copied=0
for src_dir in "$ENTRIES" "$EXTRACTION"; do
  for f in entries.json module-entries.json coverage.json graph.json concepts.json; do
    if [ -f "$src_dir/$f" ]; then
      cp "$src_dir/$f" "$SITE/data/$f"
      echo "copied $src_dir/$f -> data/$f"
      copied=$((copied + 1))
    fi
  done
done
if [ "$copied" -eq 0 ]; then
  echo "No data files found in $ENTRIES or $EXTRACTION — data/ unchanged (sample data still in place)." >&2
  exit 1
fi
echo "Done: $copied file(s) in data/. Files not supplied still fall back to sample-data/ at runtime;"
echo "supply all of entries/module-entries/coverage (and graph, if produced) before publishing."
