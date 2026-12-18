#!/usr/bin/env bash
# sync-data.sh — copy generated encyclopedia JSON into the Android assets.
#
# The web encyclopedia and this app read the same generated data. The
# generator lanes write to (relative to the gppwiki-build root):
#   entries/data/      entry records, module records, coverage
#   extraction/data/   graph edges and any extraction-side records
# This script copies whichever of the four contract files it finds there
# into app/src/main/assets/data/, replacing the bundled sample data.
# Files not found are left as they are and reported, so a partial
# generation never silently wipes a good bundle.
#
# The contract is unchanged and files are copied whole, so newer entry
# fields (aliases, authors, citations, provenance_label/provenance_note,
# what_it_is/what_it_does, search_text) pass through untouched; the app
# parses them defensively and older data without them still loads.
#
# Usage:  tools/sync-data.sh [--dry-run]
# Env:    GPPWIKI_BUILD_ROOT  override the gppwiki-build root
#                             (default: two levels above this script)

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ANDROID_DIR="$(dirname "$SCRIPT_DIR")"
BUILD_ROOT="${GPPWIKI_BUILD_ROOT:-$(dirname "$ANDROID_DIR")}"
DEST="$ANDROID_DIR/app/src/main/assets/data"
DRY_RUN=0
[ "${1:-}" = "--dry-run" ] && DRY_RUN=1

# Contract file -> candidate source directories, in priority order.
declare -A SOURCES=(
  [entries.json]="entries/data extraction/data"
  [modules.json]="entries/data extraction/data"
  [coverage.json]="entries/data extraction/data"
  [graph.json]="extraction/data entries/data"
)

mkdir -p "$DEST"
# Real generated data are transformed, not copied whole: the entries
# monolith is over 50 MB, and build-android-data.py writes the slim
# shape the app parses (roughly 32 MB of JSON, under 3 MB compressed
# in the APK). The copy loop below remains for partial or sample data.
if [ "$DRY_RUN" -eq 0 ] && [ -f "$BUILD_ROOT/entries/data/entries.json" ] \
   && command -v python3 >/dev/null 2>&1; then
  python3 "$SCRIPT_DIR/build-android-data.py"
  echo "Done: real data built into assets/data/."
  exit 0
fi
copied=0
missing=0

for file in entries.json modules.json coverage.json graph.json; do
  found=""
  for dir in ${SOURCES[$file]}; do
    if [ -f "$BUILD_ROOT/$dir/$file" ]; then
      found="$BUILD_ROOT/$dir/$file"
      break
    fi
  done
  if [ -z "$found" ]; then
    echo "MISSING  $file (looked in: ${SOURCES[$file]} under $BUILD_ROOT) — keeping bundled copy"
    missing=$((missing + 1))
    continue
  fi
  # Refuse to bundle invalid JSON; a broken generation should fail here,
  # not on a reader's phone.
  if command -v python3 >/dev/null 2>&1; then
    if ! python3 -c 'import json,sys; json.load(open(sys.argv[1]))' "$found" 2>/dev/null; then
      echo "INVALID  $found is not valid JSON — not copied" >&2
      exit 1
    fi
  fi
  if [ "$DRY_RUN" -eq 1 ]; then
    echo "WOULD COPY  $found -> $DEST/$file"
  else
    cp "$found" "$DEST/$file"
    echo "COPIED   $found -> assets/data/$file"
  fi
  copied=$((copied + 1))
done

echo "Done: $copied copied, $missing missing."
if [ "$copied" -eq 0 ]; then
  echo "No generated data found; the app still bundles the sample data." >&2
  echo "Generate entries/extraction data first, or set GPPWIKI_BUILD_ROOT." >&2
  exit 2
fi
