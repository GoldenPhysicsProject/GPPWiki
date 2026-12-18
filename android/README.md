# GPPWiki for Android

The Android edition of GPPWiki, the encyclopedia of the GPPVerify
formalisation: an article for every Lean statement, module and concept,
with the dependency web between them. It reads the same generated JSON
as the web encyclopedia, bundled into the app, so reading and search
work fully offline. The app requests no network permission; source
links open in the reader's browser.

The package is `org.goldenphysics.gppwiki`. The app has a single activity and is written in Kotlin with Jetpack Compose and Material 3. The dark and light themes follow the system theme, and the gold colour `#D99A16` is used for accent lines only.

## Screens

- **Home** shows the coverage counts, the curated reading paths, the topics, and the modules.
- **Search** provides offline full-text search over the bundled entries. The search covers
  titles, Lean names, aliases, authors, citations, provenance in both its wire value and its plain label, statements, docstrings, explanations, modules, topics, and the producer `search_text`. Every word must match; title,
  alias, and author matches rank first. Status and provenance dropdown
  filters narrow the results, and a filter on its own browses that set.
- **Article** shows the statement, the status, which is proved, stub, or open, the provenance badge and note in plain language, the authors, and the aliases. It shows the "What it is" and "What it does" explanation where the data provides it, the citations with tappable arXiv, DOI, and URL links, the dependencies and dependents as navigation, and a link to the source. Entries whose provenance audit is
  pending say so in the header and read as generated drafts, not
  finished articles.
- **Module** and **Topic** show the entries in each module or topic, together with the status counts.
- **Dependency graph** shows a neighbourhood canvas for one entry, with gold lines to the entries that it depends on and grey lines to the entries that depend on it, and the same neighbours appear as tappable lists below the canvas.

Navigation is a hand-kept back stack in `ui/App.kt`; there is no
navigation library. JSON parsing uses `org.json` from the Android
framework, so there is no serialization dependency. The parser reads
every field defensively (`opt*` accessors with defaults, unknown fields
ignored) and derives modules, coverage and graph edges from the entries
if those files are absent, so generator changes do not break old builds.

## Simulations

The web encyclopedia has three interactive simulations, and the Android
edition is to carry the same three from the same shared logic. The full
specification, including formulas, ranges, exact and illustrative labels,
and the acceptance test vectors, is in `../site/simulations/README.md`.
No simulation code exists in this scaffold yet, and this section is the
specification for adding it.

- **The disk and shadow explorer** computes w = s/(1−s) for s = σ + it,
  with σ in [−0.5, 1.5] and t in [−10, 10]. It shows the shadow 1−s, the
  conjugate quartet, the modulus |w|, and the interior, critical, or
  exterior classification. The point s = 1 is the pole and reads as
  undefined. The map and the classification are exact, and the wider
  hemispheres reading is illustrative exposition.
- **The prime-window explorer** computes annihilator visibility for a
  window of length L in [0.25, 3]. A term at lag v is visible exactly when
  v < L, which is the autocorrelation support rule of a finite rectangular
  window, and the prime lags log 2, log 3, and log 5 are marked. The
  coefficient A₂ = 2 log 2/√2 is displayed as a stated coefficient. The
  application to the sewing identity is a finite-window illustration, not
  a proof.
- **The Virasoro mode explorer** computes c = 1 + 12τ², h = 1/4 + τ², and
  κ = 1/2 + iτ for τ in [0, 5], with the shadow τ ↦ −τ. The algebra is
  exact. The Virasoro stack is not on the main branch of GPPVerify at the
  pinned commit, and the screen states that status in the same words as
  the web page until the stack merges.

The port translates `../site/simulations/sim-core.js` function for
function into Kotlin, for example `ui/simulations/SimCore.kt`, with the
same ranges, steps, and `Double` arithmetic. Each screen uses a Material 3
slider and a numeric text field per parameter, the same preset buttons,
the same readout tables as text, and a Compose `Canvas` per panel with the
gold `#D99A16` used for lines only. The exact and illustrative scope
statements are copied from the web pages without weakening. Nothing
animates, so reduced motion is respected by construction, and no action is
touch-only. The acceptance test is the test-vector table in
`../site/simulations/README.md`, reproduced to within 1e-12.

## Data

The data are bundled under `app/src/main/assets/data/`, and the files have the following shapes.

| File | Shape |
|---|---|
| `entries.json` | list of `{slug, name, title, kind, module, topic, statement, docstring, status, entry_state, dependencies, dependents, source_url}` plus optional `aliases[]`, `authors[]`, `citations[]` (`{authors, year, title, arxiv, doi, url, relation}`), `provenance_label`, `provenance_note`, `explanation`, `what_it_is`, `what_it_does`, `figures[]`, `search_text` |
| `modules.json` | list of `{module, topic, entry_count, proved, stub, open, slugs}` |
| `coverage.json` | `{generated_from, total_entries, total_modules, proved, stub, open, by_topic[]}` |
| `graph.json` | `{nodes: [slug], edges: [{from, to}]}` where `from` depends on `to` |

Provenance labels (`provenance_label`) state where each result comes
from; the app shows the plain-language form: `gpp-native-novel`
(GPP-native novel result), `gpp-formalization-known` (GPP formalization
of a known result), `external-imported` (imported from external work),
`classical-transcribed` (classical result, transcribed),
`definition-construction` (definition / construction), `falsifier-nogo`
(falsifier / no-go result), `conjecture-open` (conjecture / open
obligation), `stub`, `numerical-evidence` (numerical evidence), and
`unclassified-audit-pending` (unclassified — audit pending). A missing
or unknown label reads as unclassified, never as a guess. Parsing is
defensive throughout: aliases/authors accept strings or `{name}`
objects, citation years accept numbers or strings, provenance accepts a
`{label, note}` object, explanation accepts a string or `{what, does}`
object, and `entries.json` accepts a bare array or the web
`{entries: [...]}` shape.

Entries and modules may carry `figures[]` records in the schema
documented in `../entries/README.md` under "Figures": each record is
`{id, kind, title, caption, alt_text, src, source, pinned_commit,
data_basis}` with optional `label` and, for kind `table`, optional
`table: {columns, rows}`. The repository parses figures defensively and
drops any record without a kind in `diagram | plot | table |
dependency-graph`, a title, a caption, and alt text. The article screen
shows each figure's title, label, caption, table rows, alt text, data
basis, pinned commit, and source as text, because figure image assets
are not bundled into the app yet. Static figures remain labelled exact
or illustrative. Interactive simulations are a separate lane: where a
mechanism is genuinely explorable, a simulation computes the actual
mathematics for the reader to explore, and a simulation is never
presented as a proof.

What ships in this scaffold is **sample data**: 30 hand-written
illustrative entries (22 proved, 4 stubs, 4 open) across 24 modules,
marked `"generated_from": "sample"` and `"entry_state": "sample"`. The
app says so on the home screen while sample data is bundled. Sample
provenance (labelled sample in every note, stamped by
`tools/enrich-sample-data.py`, which refuses to run on real data):
GPP-native novel 2, GPP formalization of a known result 7,
external-imported 0 (the Alpöge example is the web sample's entry; here
Alpöge appears as a citation), classical-transcribed 2,
definition/construction 9, falsifier/no-go 1, conjecture/open 3, stub 4,
numerical-evidence 0 (not faked), unclassified-audit-pending 2.

The following command replaces the sample data with the real generated data.

```sh
tools/sync-data.sh            # or --dry-run to preview
```

The script copies the four contract files from `../entries/data/` and
`../extraction/data/` (relative to the `gppwiki-build` root; override
with `GPPWIKI_BUILD_ROOT`), validates each as JSON before copying, and
leaves the bundled copy in place for any file the generators have not
produced yet. The contract is unchanged and files are copied whole, so
the newer entry fields (aliases, authors, citations, provenance,
what-it-is/does, `search_text`) pass through untouched. Rebuild the app
after syncing; data updates ship as app updates, by design, since the
app is offline.

Reading paths on the home screen are curated slug lists in
`ui/Screens.kt`. Slugs absent from the bundled data are skipped and a
path with no surviving entries is hidden, so the paths must be
re-curated against real slugs once generated data lands.

## Building

The build requirements are the following.

- The build requires JDK 17.
- The build requires the Android SDK with platform 35 and build-tools 35. The compile and target SDK are 35, and the minimum SDK is 26.
- The build requires Gradle 8.9, which is pinned in `gradle/wrapper/gradle-wrapper.properties`, Android Gradle Plugin 8.7.3, Kotlin 2.0.21, and Compose BOM 2024.12.01.

The first build uses the following commands.

```sh
# Generate the wrapper jar/scripts once (not committed in this scaffold):
gradle wrapper --gradle-version 8.9
./gradlew assembleDebug
# APK: app/build/outputs/apk/debug/app-debug.apk
```

Opening the folder in Android Studio (Ladybug or newer) does the same:
it generates the wrapper, downloads the SDK components it needs, and
syncs the project. First sync downloads Compose and its dependencies
from Google Maven / Maven Central; after that, builds are offline.

The release build command `./gradlew bundleRelease` produces an unsigned AAB until signing is configured, as the section below describes.

## Honest state

The first compile succeeded in GitHub Actions on 2026-12-18
(run 50317549604): `assembleDebug`, `lintDebug`, and
`testDebugUnitTest` all passed with no Kotlin compile errors, and the
workflow in `.github/workflows/android.yml` rebuilds on every change
under `android/`. The CI build bundles the real encyclopedia data by
running `tools/build-android-data.py`, which assembles the entries
from the topic-split files under `data/` when the entries monolith is
absent, and uploads the debug APK as the `gppwiki-android-debug`
artifact. The app has not yet been run on an emulator or a device, so
startup time and memory while parsing the full entry set, the dark
and light themes, long statements, and search behaviour at real data
scale remain to be checked on hardware. The local build machine's
Gradle daemon socket is broken in that environment, so CI is the
build route of record; Android Studio on a workstation also works.

## Remaining before release

1. **Device check.** Run the debug APK on an emulator or a device and check startup time and memory, the dark and light themes, long statements, and search behaviour at real data scale. Parsing runs off the main thread, but search is a linear scan, which is acceptable at that scale and must be revisited if it ever ceases to be acceptable.
2. **Real data.** CI bundles the real generated data on every build. The reading-path slugs must be re-curated against real slugs, and the counts must be confirmed against the web encyclopedia at each release.
3. **Signing (Daniel's step).** Create the release keystore once and keep it backed up outside the repository: `keytool -genkeypair -v -keystore gppwiki-release.jks -alias gppwiki -keyalg RSA -keysize 2048 -validity 10000`. Store the keystore and its passwords in the vault, never in git. Then add a `signingConfigs` release block in `app/build.gradle.kts` reading `keystore.properties` (gitignored) locally or the `GPPWIKI_KEYSTORE_BASE64`, `GPPWIKI_KEYSTORE_PASSWORD`, `GPPWIKI_KEY_ALIAS`, and `GPPWIKI_KEY_PASSWORD` secrets in CI, enable minification for release, test the shrunk build, and produce the signed bundle with `./gradlew bundleRelease`. Enrol in Play App Signing at first upload so Google holds the app signing key and the upload key can be reset if it is ever lost.
4. **Icons.** The launcher icon is a placeholder gold ring drawn as a vector in `res/drawable/ic_launcher_foreground.xml`. It must be replaced with the final artwork, and a monochrome layer must be added for themed icons.
5. **Play listing.** The store listing text and screenshots, the content rating, the data-safety form, and the privacy policy URL must be prepared, and the closed testing track must be used first. The data-safety form is short because the app collects nothing and has no network permission.
6. **Versioning.** The `versionCode` and `versionName` in `app/build.gradle.kts` must be increased for each release, and data refreshes must be tied to releases.

## Layout

```
android/
  settings.gradle.kts, build.gradle.kts, gradle.properties
  gradle/wrapper/gradle-wrapper.properties
  tools/sync-data.sh
  tools/enrich-sample-data.py   stamps sample provenance/citations (sample only)
  app/
    build.gradle.kts
    src/main/
      AndroidManifest.xml
      assets/data/*.json            bundled (sample) encyclopedia data
      java/org/goldenphysics/gppwiki/
        MainActivity.kt             loads data off-thread, hosts the UI
        data/Models.kt              contract types
        data/Repository.kt          org.json parsing + offline search
        ui/Theme.kt                 dark/light, gold-line house style
        ui/Components.kt            status chips, entry rows, headings
        ui/Screens.kt               home, search, article, module,
                                    topic, dependency graph
        ui/App.kt                   back stack + top bar
      res/                          strings, theme, launcher icon
```

## Real data state (2026-12-18)

The app now bundles real data at GPPVerify commit
`29eb87b7d2e2f1931d46c6b279c9b4328ed4726e`, built by
`tools/build-android-data.py` through `tools/sync-data.sh`. The entries
monolith is over 50 MB, so the bundled entries are the slim shape the
app parses, with search text truncated to 400 characters, blueprint
references dropped, and dependencies and dependents as slug lists. The
bundled assets total about 39 MB of JSON, and the entries file
compresses to about 2.8 MB, which Android asset compression carries in
the APK. The bundle holds 18,388 entries, 1,714 modules, and 46,652
declaration dependency edges. Parsing loads every entry at startup, so
the device check must measure startup time and memory on real
hardware. The first compile itself succeeded in CI on 2026-12-18, as
the honest-state section above records.

## Repository data exclusions and the sync step

The repository does not carry the two large regenerable Android assets,
`app/src/main/assets/data/entries.json` and
`app/src/main/assets/data/graph.json`, because both are rebuilt from the
generated encyclopedia data and together they add roughly 38 MB of JSON
that would go stale at the next extraction. The smaller
`assets/data/coverage.json` and `assets/data/modules.json` files are
carried in the repository. Before the first compile, and after every
data regeneration, the bundled assets must be rebuilt by running
`tools/sync-data.sh` from the `android/` directory. That script requires
`entries/data/entries.json` at the repository root, which is itself
regenerated by the entries generator and is not carried in the
repository, so the full order is extraction, then entry generation,
then the Android sync. The sync writes the slim entries file, the
declaration graph, the module records, and the coverage record into
`app/src/main/assets/data/`, and the resulting `entries.json` and
`graph.json` should not be committed back.
