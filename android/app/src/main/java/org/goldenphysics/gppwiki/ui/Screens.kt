package org.goldenphysics.gppwiki.ui

import android.content.Intent
import android.net.Uri
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Clear
import androidx.compose.material.icons.filled.OpenInNew
import androidx.compose.material.icons.filled.Search
import androidx.compose.material3.Button
import androidx.compose.material3.DropdownMenu
import androidx.compose.material3.DropdownMenuItem
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.drawText
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.rememberTextMeasurer
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import org.goldenphysics.gppwiki.data.Entry
import org.goldenphysics.gppwiki.data.EntryStatus
import org.goldenphysics.gppwiki.data.ProvenanceLabel
import org.goldenphysics.gppwiki.data.WikiData
import org.goldenphysics.gppwiki.data.WikiRepository
import kotlin.math.cos
import kotlin.math.min
import kotlin.math.sin

// ---------------------------------------------------------------- home

private data class ReadingPath(
    val title: String,
    val description: String,
    val slugs: List<String>
)

/**
 * Curated reading paths, by slug. Slugs absent from the bundled data are
 * skipped, so a path degrades gracefully when real data replaces the
 * sample; a path with no surviving entries is hidden.
 */
private val ReadingPaths = listOf(
    ReadingPath(
        "The shadow involution, from the definition up",
        "This path presents the map Δ ↦ d − Δ, its fixed line, and the disk coordinate in which the critical line is the unit circle.",
        listOf(
            "shadow-involution", "shadow-involution-involutive",
            "shadow-fixed-line", "disk-coordinate",
            "disk-shadow-inversion", "critical-line-unit-circle"
        )
    ),
    ReadingPath(
        "Why the zeros are on the line",
        "This path presents the identification s = Δ, the e_corr sewing identity, and what has been shown independent of the present package.",
        listOf(
            "shadow-iso", "e-corr", "e-corr-sewing-identity",
            "sewing-adjunction-independence", "identification-implies-rh"
        )
    ),
    ReadingPath(
        "Half-densities and the reference measure",
        "This path presents the pairing that needs no chosen measure and its covariance under a change of reference.",
        listOf(
            "half-density", "half-density-pairing",
            "reference-measure-covariance"
        )
    )
)

@Composable
fun HomeScreen(
    data: WikiData,
    onOpenEntry: (String) -> Unit,
    onOpenTopic: (String) -> Unit,
    onOpenModule: (String) -> Unit,
    onOpenSearch: () -> Unit
) {
    val coverage = data.coverage
    LazyColumn(
        modifier = Modifier.fillMaxSize(),
        contentPadding = PaddingValues(vertical = 16.dp)
    ) {
        item {
            Column(modifier = Modifier.padding(horizontal = 16.dp)) {
                Text(
                    text = "GPPWiki",
                    style = MaterialTheme.typography.headlineMedium
                )
                Spacer(Modifier.height(4.dp))
                HorizontalDivider(thickness = 2.dp, color = GoldLine)
                Spacer(Modifier.height(8.dp))
                Text(
                    text = "GPPWiki is an encyclopedia of the GPPVerify formalisation. " +
                        "It contains an article for every statement, module, and concept, together with " +
                        "what each result is and does, where it comes from, " +
                        "and the dependency web between them. Reading and " +
                        "search work fully offline.",
                    style = MaterialTheme.typography.bodyLarge
                )
                Spacer(Modifier.height(12.dp))
                Text(
                    text = "${coverage.totalEntries} entries · " +
                        "${coverage.totalModules} modules · " +
                        "${coverage.proved} proved · " +
                        "${coverage.stub} stubs · " +
                        "${coverage.open} open",
                    style = MaterialTheme.typography.labelMedium,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )
                if (data.isSampleData) {
                    Spacer(Modifier.height(4.dp))
                    Text(
                        text = "The bundled data are sample data and are shown for demonstration. " +
                            "Entries are illustrative and are not extracted " +
                            "from GPPVerify. Run tools/sync-data.sh to " +
                            "replace it with the generated encyclopedia data.",
                        style = MaterialTheme.typography.labelMedium,
                        color = MaterialTheme.colorScheme.onSurfaceVariant
                    )
                }
                Spacer(Modifier.height(16.dp))
                OutlinedButton(
                    onClick = onOpenSearch,
                    modifier = Modifier.fillMaxWidth()
                ) {
                    Icon(Icons.Filled.Search, contentDescription = null)
                    Spacer(Modifier.width(8.dp))
                    Text("Search the encyclopedia")
                }
                Spacer(Modifier.height(24.dp))
            }
        }

        item {
            SectionHeading(
                "Reading paths",
                modifier = Modifier.padding(horizontal = 16.dp)
            )
        }
        items(ReadingPaths) { path ->
            val steps = path.slugs.mapNotNull { data.entry(it) }
            if (steps.isNotEmpty()) {
                Column(modifier = Modifier.padding(horizontal = 16.dp)) {
                    Text(path.title, style = MaterialTheme.typography.titleMedium)
                    Text(
                        path.description,
                        style = MaterialTheme.typography.bodyMedium,
                        color = MaterialTheme.colorScheme.onSurfaceVariant
                    )
                }
                steps.forEachIndexed { index, entry ->
                    NavRow(
                        title = "${index + 1}. ${entry.title}",
                        subtitle = entry.name,
                        onClick = { onOpenEntry(entry.slug) }
                    )
                }
                Spacer(Modifier.height(12.dp))
            }
        }

        item {
            Spacer(Modifier.height(12.dp))
            SectionHeading(
                "Topics",
                modifier = Modifier.padding(horizontal = 16.dp)
            )
        }
        items(coverage.byTopic) { topic ->
            NavRow(
                title = topic.topic,
                subtitle = "${topic.proved} proved · ${topic.stub} stubs · ${topic.open} open",
                trailing = "${topic.total}",
                onClick = { onOpenTopic(topic.topic) }
            )
        }

        item {
            Spacer(Modifier.height(24.dp))
            SectionHeading(
                "Modules",
                modifier = Modifier.padding(horizontal = 16.dp)
            )
        }
        items(data.modules) { module ->
            NavRow(
                title = module.module,
                subtitle = module.topic,
                trailing = "${module.entryCount}",
                onClick = { onOpenModule(module.module) }
            )
        }
    }
}

// ---------------------------------------------------------------- search

@Composable
fun SearchScreen(
    data: WikiData,
    onOpenEntry: (String) -> Unit
) {
    var query by remember { mutableStateOf("") }
    var status by remember { mutableStateOf<EntryStatus?>(null) }
    var provenance by remember { mutableStateOf<ProvenanceLabel?>(null) }
    val results = remember(query, status, provenance, data) {
        WikiRepository.search(data, query, status, provenance)
    }
    val browsing = query.isBlank() && (status != null || provenance != null)

    Column(modifier = Modifier.fillMaxSize()) {
        OutlinedTextField(
            value = query,
            onValueChange = { query = it },
            modifier = Modifier
                .fillMaxWidth()
                .padding(16.dp),
            singleLine = true,
            label = { Text("Search title, alias, author, citation, text") },
            leadingIcon = { Icon(Icons.Filled.Search, contentDescription = null) },
            trailingIcon = {
                if (query.isNotEmpty()) {
                    IconButton(onClick = { query = "" }) {
                        Icon(Icons.Filled.Clear, contentDescription = "Clear search")
                    }
                }
            }
        )
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .padding(horizontal = 16.dp),
            horizontalArrangement = Arrangement.spacedBy(8.dp)
        ) {
            FilterMenu(
                label = "Status",
                selected = status?.label ?: "All statuses",
                options = listOf<Pair<String, EntryStatus?>>(
                    "All statuses" to null,
                    "Proved" to EntryStatus.PROVED,
                    "Stub" to EntryStatus.STUB,
                    "Open" to EntryStatus.OPEN,
                    "Definition" to EntryStatus.DEFINITION
                ),
                modifier = Modifier.weight(1f),
                onSelect = { status = it }
            )
            FilterMenu(
                label = "Provenance",
                selected = provenance?.label ?: "All provenance",
                options = listOf<Pair<String, ProvenanceLabel?>>(
                    "All provenance" to null
                ) + ProvenanceLabel.entries.map { label ->
                    "${label.label} (${data.provenanceCounts[label] ?: 0})" to label
                },
                modifier = Modifier.weight(1f),
                onSelect = { provenance = it }
            )
        }
        Spacer(Modifier.height(8.dp))
        when {
            query.isBlank() && !browsing -> Text(
                text = "Search runs over the bundled entries on this device and covers " +
                    "titles, aliases, authors, citations, provenance, and " +
                    "entry text. Every word must match, and title, alias, and " +
                    "author matches rank first. A status or provenance " +
                    "filter on its own browses that set.",
                style = MaterialTheme.typography.bodyMedium,
                color = MaterialTheme.colorScheme.onSurfaceVariant,
                modifier = Modifier.padding(horizontal = 16.dp)
            )
            results.isEmpty() -> Text(
                text = if (browsing) {
                    "No entries carry this status and provenance combination."
                } else {
                    "No entries match \"$query\" with these filters."
                },
                style = MaterialTheme.typography.bodyMedium,
                color = MaterialTheme.colorScheme.onSurfaceVariant,
                modifier = Modifier.padding(horizontal = 16.dp)
            )
            else -> LazyColumn(modifier = Modifier.fillMaxSize()) {
                item {
                    Text(
                        text = "${results.size} " +
                            "result${if (results.size == 1) "" else "s"}" +
                            if (browsing) " in this filtered set" else "",
                        style = MaterialTheme.typography.labelMedium,
                        color = MaterialTheme.colorScheme.onSurfaceVariant,
                        modifier = Modifier.padding(horizontal = 16.dp, vertical = 4.dp)
                    )
                }
                items(results, key = { it.slug }) { entry ->
                    EntryRow(entry) { onOpenEntry(entry.slug) }
                    HorizontalDivider(
                        modifier = Modifier.padding(horizontal = 16.dp),
                        color = MaterialTheme.colorScheme.outlineVariant
                    )
                }
            }
        }
    }
}

/** A labelled dropdown filter; [options] pairs display text with values. */
@Composable
private fun <T> FilterMenu(
    label: String,
    selected: String,
    options: List<Pair<String, T>>,
    modifier: Modifier = Modifier,
    onSelect: (T) -> Unit
) {
    var expanded by remember { mutableStateOf(false) }
    Box(modifier = modifier) {
        OutlinedButton(
            onClick = { expanded = true },
            modifier = Modifier.fillMaxWidth()
        ) {
            Column(modifier = Modifier.weight(1f)) {
                Text(
                    text = label,
                    style = MaterialTheme.typography.labelMedium,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )
                Text(
                    text = selected,
                    style = MaterialTheme.typography.bodyMedium,
                    maxLines = 1
                )
            }
        }
        DropdownMenu(
            expanded = expanded,
            onDismissRequest = { expanded = false }
        ) {
            options.forEach { (text, value) ->
                DropdownMenuItem(
                    text = { Text(text) },
                    onClick = {
                        onSelect(value)
                        expanded = false
                    }
                )
            }
        }
    }
}

// ---------------------------------------------------------------- article

@Composable
fun ArticleScreen(
    data: WikiData,
    slug: String,
    onOpenEntry: (String) -> Unit,
    onOpenModule: (String) -> Unit,
    onOpenGraph: (String) -> Unit
) {
    val entry = data.entry(slug)
    if (entry == null) {
        MissingEntry(slug)
        return
    }
    val context = LocalContext.current
    val dependencies = entry.dependencies.mapNotNull { data.entry(it) }
    val dependents = entry.dependents.mapNotNull { data.entry(it) }

    LazyColumn(
        modifier = Modifier.fillMaxSize(),
        contentPadding = PaddingValues(16.dp)
    ) {
        item {
            Text(entry.title, style = MaterialTheme.typography.headlineMedium)
            Spacer(Modifier.height(4.dp))
            HorizontalDivider(thickness = 2.dp, color = GoldLine)
            Spacer(Modifier.height(10.dp))
            Row(verticalAlignment = Alignment.CenterVertically) {
                StatusChip(entry.status)
                Spacer(Modifier.width(8.dp))
                Text(
                    text = listOf(entry.kind, entry.topic)
                        .filter { it.isNotEmpty() }.joinToString(" · "),
                    style = MaterialTheme.typography.labelMedium,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )
            }
            Spacer(Modifier.height(8.dp))
            ProvenanceChip(entry.provenanceLabel)
            if (entry.provenanceLabel ==
                ProvenanceLabel.UNCLASSIFIED_AUDIT_PENDING
            ) {
                Spacer(Modifier.height(4.dp))
                Text(
                    text = "This is a generated entry, and its provenance audit is pending. " +
                        "This article is a draft until the audit records " +
                        "where the result comes from.",
                    style = MaterialTheme.typography.bodyMedium,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )
            }
            if (entry.authors.isNotEmpty()) {
                Spacer(Modifier.height(8.dp))
                Text(
                    text = "By " + entry.authors.joinToString(", "),
                    style = MaterialTheme.typography.bodyMedium,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )
            }
            if (entry.aliases.isNotEmpty()) {
                Spacer(Modifier.height(4.dp))
                Text(
                    text = "This entry is also known as " + entry.aliases.joinToString("; ") + ".",
                    style = MaterialTheme.typography.bodyMedium,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )
            }
            Spacer(Modifier.height(8.dp))
            Text(
                text = entry.name,
                style = MaterialTheme.typography.bodyLarge.copy(
                    fontFamily = FontFamily.Monospace
                )
            )
            Text(
                text = entry.module,
                style = MaterialTheme.typography.bodyMedium.copy(
                    fontFamily = FontFamily.Monospace
                ),
                color = MaterialTheme.colorScheme.onSurfaceVariant
            )
            Spacer(Modifier.height(16.dp))
        }

        if (entry.statement.isNotEmpty()) {
            item {
                SectionHeading("Statement")
                Surface(
                    shape = RoundedCornerShape(8.dp),
                    color = MaterialTheme.colorScheme.surfaceVariant,
                    border = BorderStroke(1.dp, GoldLine),
                    modifier = Modifier.fillMaxWidth()
                ) {
                    Text(
                        text = entry.statement,
                        style = MaterialTheme.typography.bodyMedium.copy(
                            fontFamily = FontFamily.Monospace
                        ),
                        modifier = Modifier.padding(12.dp)
                    )
                }
                Spacer(Modifier.height(20.dp))
            }
        }

        item {
            SectionHeading("Provenance")
            Text(
                text = entry.provenanceLabel.label +
                    " (" + entry.provenanceLabel.wire + ")",
                style = MaterialTheme.typography.bodyLarge
            )
            Spacer(Modifier.height(4.dp))
            Text(
                text = entry.provenanceNote.ifEmpty {
                    if (entry.provenanceLabel ==
                        ProvenanceLabel.UNCLASSIFIED_AUDIT_PENDING
                    ) {
                        "This entry has not yet been audited for provenance. " +
                            "Treat its origin as unclassified until the audit " +
                            "records where the result comes from."
                    } else {
                        "No provenance note is recorded for this entry."
                    }
                },
                style = MaterialTheme.typography.bodyMedium,
                color = MaterialTheme.colorScheme.onSurfaceVariant
            )
            Spacer(Modifier.height(20.dp))
        }

        if (entry.whatItIs.isNotEmpty()) {
            item {
                SectionHeading("What it is")
                Text(entry.whatItIs, style = MaterialTheme.typography.bodyLarge)
                Spacer(Modifier.height(20.dp))
            }
        }
        if (entry.whatItDoes.isNotEmpty()) {
            item {
                SectionHeading("What it does")
                Text(entry.whatItDoes, style = MaterialTheme.typography.bodyLarge)
                Spacer(Modifier.height(20.dp))
            }
        }
        if (entry.explanation.isNotEmpty()) {
            item {
                SectionHeading("Explanation")
                Text(entry.explanation, style = MaterialTheme.typography.bodyLarge)
                Spacer(Modifier.height(20.dp))
            }
        } else if (entry.whatItIs.isEmpty() && entry.whatItDoes.isEmpty() &&
            entry.docstring.isNotEmpty()
        ) {
            item {
                SectionHeading("Explanation")
                Text(entry.docstring, style = MaterialTheme.typography.bodyLarge)
                Spacer(Modifier.height(20.dp))
            }
        }

        if (entry.figures.isNotEmpty()) {
            item { SectionHeading("Figures") }
            items(entry.figures) { figure ->
                Column(modifier = Modifier.padding(bottom = 16.dp)) {
                    Text(
                        text = figure.title,
                        style = MaterialTheme.typography.titleMedium
                    )
                    if (figure.label.isNotEmpty()) {
                        Text(
                            text = figure.label,
                            style = MaterialTheme.typography.bodyMedium,
                            color = MaterialTheme.colorScheme.onSurfaceVariant
                        )
                    }
                    Text(
                        text = figure.caption,
                        style = MaterialTheme.typography.bodyLarge
                    )
                    if (figure.tableRows.isNotEmpty()) {
                        Spacer(Modifier.height(8.dp))
                        Text(
                            text = figure.tableColumns.joinToString(" · "),
                            style = MaterialTheme.typography.bodyMedium
                        )
                        figure.tableRows.forEach { row ->
                            Text(
                                text = row.joinToString(" · "),
                                style = MaterialTheme.typography.bodyMedium
                            )
                        }
                    }
                    Spacer(Modifier.height(8.dp))
                    Text(
                        text = "Figure description: " + figure.altText,
                        style = MaterialTheme.typography.bodyMedium,
                        color = MaterialTheme.colorScheme.onSurfaceVariant
                    )
                    val figureMeta = listOf(
                        figure.dataBasis,
                        if (figure.pinnedCommit.isNotEmpty()) {
                            "Pinned commit " + figure.pinnedCommit
                        } else {
                            ""
                        },
                        if (figure.source.isNotEmpty()) {
                            "Source: " + figure.source
                        } else {
                            ""
                        }
                    ).filter { it.isNotEmpty() }.joinToString(" · ")
                    if (figureMeta.isNotEmpty()) {
                        Text(
                            text = figureMeta,
                            style = MaterialTheme.typography.bodyMedium,
                            color = MaterialTheme.colorScheme.onSurfaceVariant
                        )
                    }
                }
            }
            item { Spacer(Modifier.height(8.dp)) }
        }

        if (entry.citations.isNotEmpty()) {
            item { SectionHeading("Citations") }
            items(entry.citations) { citation ->
                Column(modifier = Modifier.padding(bottom = 12.dp)) {
                    Text(
                        text = citation.text,
                        style = MaterialTheme.typography.bodyLarge
                    )
                    citation.links.forEach { (label, href) ->
                        OutlinedButton(
                            onClick = {
                                val intent = Intent(
                                    Intent.ACTION_VIEW, Uri.parse(href)
                                )
                                runCatching { context.startActivity(intent) }
                            },
                            modifier = Modifier.padding(top = 4.dp)
                        ) {
                            Icon(
                                Icons.Filled.OpenInNew,
                                contentDescription = null
                            )
                            Spacer(Modifier.width(8.dp))
                            Text(label)
                        }
                    }
                }
            }
            item { Spacer(Modifier.height(8.dp)) }
        }

        item {
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.spacedBy(8.dp)
            ) {
                OutlinedButton(
                    onClick = { onOpenGraph(entry.slug) },
                    modifier = Modifier.weight(1f)
                ) { Text("Dependency graph") }
                OutlinedButton(
                    onClick = { onOpenModule(entry.module) },
                    modifier = Modifier.weight(1f)
                ) { Text("Module") }
            }
            Spacer(Modifier.height(20.dp))
        }

        item { SectionHeading("Depends on (${dependencies.size})") }
        if (dependencies.isEmpty()) {
            item { EmptyNote("No recorded dependencies.") }
        }
        items(dependencies, key = { "dep-" + it.slug }) { dep ->
            EntryRow(dep) { onOpenEntry(dep.slug) }
        }

        item {
            Spacer(Modifier.height(16.dp))
            SectionHeading("Used by (${dependents.size})")
        }
        if (dependents.isEmpty()) {
            item { EmptyNote("Nothing in the bundled data depends on this entry yet.") }
        }
        items(dependents, key = { "used-" + it.slug }) { dep ->
            EntryRow(dep) { onOpenEntry(dep.slug) }
        }

        if (entry.sourceUrl.isNotEmpty()) {
            item {
                Spacer(Modifier.height(24.dp))
                SectionHeading("Source")
                Button(
                    onClick = {
                        val intent = Intent(Intent.ACTION_VIEW, Uri.parse(entry.sourceUrl))
                        runCatching { context.startActivity(intent) }
                    },
                    modifier = Modifier.fillMaxWidth()
                ) {
                    Icon(Icons.Filled.OpenInNew, contentDescription = null)
                    Spacer(Modifier.width(8.dp))
                    Text("View source")
                }
                Spacer(Modifier.height(8.dp))
                Text(
                    text = entry.sourceUrl,
                    style = MaterialTheme.typography.labelMedium.copy(
                        fontFamily = FontFamily.Monospace
                    ),
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )
            }
        }
    }
}

// ---------------------------------------------------------------- module / topic

@Composable
fun ModuleScreen(
    data: WikiData,
    moduleName: String,
    onOpenEntry: (String) -> Unit
) {
    val info = data.module(moduleName)
    val entries = data.entriesInModule(moduleName)
    EntryListScreen(
        heading = moduleName,
        subheading = listOfNotNull(
            info?.topic?.takeIf { it.isNotEmpty() },
            info?.let { "${it.proved} proved · ${it.stub} stubs · ${it.open} open" }
        ).joinToString(" · "),
        entries = entries,
        emptyText = "No entries from this module are in the bundled data.",
        onOpenEntry = onOpenEntry
    )
}

@Composable
fun TopicScreen(
    data: WikiData,
    topic: String,
    onOpenEntry: (String) -> Unit
) {
    val entries = data.entriesInTopic(topic)
    EntryListScreen(
        heading = topic,
        subheading = "${entries.size} entries",
        entries = entries,
        emptyText = "No entries in this topic are in the bundled data.",
        onOpenEntry = onOpenEntry
    )
}

@Composable
private fun EntryListScreen(
    heading: String,
    subheading: String,
    entries: List<Entry>,
    emptyText: String,
    onOpenEntry: (String) -> Unit
) {
    LazyColumn(
        modifier = Modifier.fillMaxSize(),
        contentPadding = PaddingValues(vertical = 16.dp)
    ) {
        item {
            Column(modifier = Modifier.padding(horizontal = 16.dp)) {
                Text(heading, style = MaterialTheme.typography.titleLarge)
                Spacer(Modifier.height(4.dp))
                HorizontalDivider(thickness = 2.dp, color = GoldLine)
                if (subheading.isNotEmpty()) {
                    Spacer(Modifier.height(8.dp))
                    Text(
                        subheading,
                        style = MaterialTheme.typography.labelMedium,
                        color = MaterialTheme.colorScheme.onSurfaceVariant
                    )
                }
                Spacer(Modifier.height(12.dp))
            }
        }
        if (entries.isEmpty()) {
            item { EmptyNote(emptyText) }
        }
        items(entries, key = { it.slug }) { entry ->
            EntryRow(entry) { onOpenEntry(entry.slug) }
            HorizontalDivider(
                modifier = Modifier.padding(horizontal = 16.dp),
                color = MaterialTheme.colorScheme.outlineVariant
            )
        }
    }
}

// ---------------------------------------------------------------- graph

/**
 * Neighbourhood view of one entry: dependencies and dependents around the
 * entry itself. Gold lines run to dependencies (what this entry rests
 * on); neutral lines run to dependents (what rests on it). The lists
 * below the canvas are the tappable navigation; the canvas is the map.
 */
@Composable
fun GraphScreen(
    data: WikiData,
    slug: String,
    onOpenEntry: (String) -> Unit
) {
    val entry = data.entry(slug)
    if (entry == null) {
        MissingEntry(slug)
        return
    }
    val dependencies = entry.dependencies.mapNotNull { data.entry(it) }
    val dependents = entry.dependents.mapNotNull { data.entry(it) }
    val neighbours = dependencies.map { it to true } + dependents.map { it to false }

    val centreColor = MaterialTheme.colorScheme.onSurface
    val depColor = GoldLine
    val dependentColor = MaterialTheme.colorScheme.outline
    val labelColor = MaterialTheme.colorScheme.onSurfaceVariant
    val textMeasurer = rememberTextMeasurer()

    LazyColumn(
        modifier = Modifier.fillMaxSize(),
        contentPadding = PaddingValues(16.dp)
    ) {
        item {
            Text(
                "Dependency graph",
                style = MaterialTheme.typography.titleLarge
            )
            Spacer(Modifier.height(4.dp))
            HorizontalDivider(thickness = 2.dp, color = GoldLine)
            Spacer(Modifier.height(8.dp))
            Text(
                entry.title,
                style = MaterialTheme.typography.bodyLarge
            )
            Text(
                text = "The gold lines run to the entries that this entry depends on, and the grey lines run to the entries that use this entry.",
                style = MaterialTheme.typography.labelMedium,
                color = MaterialTheme.colorScheme.onSurfaceVariant
            )
            Spacer(Modifier.height(12.dp))

            if (neighbours.isEmpty()) {
                EmptyNote("This entry has no recorded neighbours in the bundled data.")
            } else {
                Surface(
                    shape = RoundedCornerShape(8.dp),
                    color = MaterialTheme.colorScheme.surface,
                    border = BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant),
                    modifier = Modifier.fillMaxWidth()
                ) {
                    Canvas(
                        modifier = Modifier
                            .fillMaxWidth()
                            .height(320.dp)
                            .semantics {
                                contentDescription =
                                    "Dependency map for ${entry.title}: " +
                                        "${dependencies.size} dependencies, " +
                                        "${dependents.size} dependents. " +
                                        "The same entries are listed below."
                            }
                    ) {
                        val centre = Offset(size.width / 2f, size.height / 2f)
                        val radius = min(size.width, size.height) / 2f - 56.dp.toPx()
                        neighbours.forEachIndexed { index, (neighbour, isDependency) ->
                            val angle = (2.0 * Math.PI * index / neighbours.size) -
                                Math.PI / 2.0
                            val point = Offset(
                                centre.x + (radius * cos(angle)).toFloat(),
                                centre.y + (radius * sin(angle)).toFloat()
                            )
                            drawLine(
                                color = if (isDependency) depColor else dependentColor,
                                start = centre,
                                end = point,
                                strokeWidth = 1.5.dp.toPx()
                            )
                            drawCircle(
                                color = if (isDependency) depColor else dependentColor,
                                radius = 5.dp.toPx(),
                                center = point
                            )
                            val label = neighbour.name.take(22)
                            val measured = textMeasurer.measure(
                                text = label,
                                style = TextStyle(color = labelColor, fontSize = 10.sp)
                            )
                            drawText(
                                textLayoutResult = measured,
                                topLeft = Offset(
                                    point.x - measured.size.width / 2f,
                                    point.y + 8.dp.toPx()
                                )
                            )
                        }
                        drawCircle(
                            color = centreColor,
                            radius = 7.dp.toPx(),
                            center = centre
                        )
                        drawCircle(
                            color = GoldLine,
                            radius = 11.dp.toPx(),
                            center = centre,
                            style = androidx.compose.ui.graphics.drawscope.Stroke(
                                width = 1.5.dp.toPx()
                            )
                        )
                    }
                }
            }
            Spacer(Modifier.height(20.dp))
        }

        item { SectionHeading("Depends on (${dependencies.size})") }
        if (dependencies.isEmpty()) item { EmptyNote("No recorded dependencies.") }
        items(dependencies, key = { "gdep-" + it.slug }) { dep ->
            EntryRow(dep) { onOpenEntry(dep.slug) }
        }
        item {
            Spacer(Modifier.height(16.dp))
            SectionHeading("Used by (${dependents.size})")
        }
        if (dependents.isEmpty()) {
            item { EmptyNote("Nothing in the bundled data depends on this entry yet.") }
        }
        items(dependents, key = { "gused-" + it.slug }) { dep ->
            EntryRow(dep) { onOpenEntry(dep.slug) }
        }
    }
}

// ---------------------------------------------------------------- shared bits

@Composable
private fun EmptyNote(text: String) {
    Text(
        text = text,
        style = MaterialTheme.typography.bodyMedium,
        color = MaterialTheme.colorScheme.onSurfaceVariant,
        modifier = Modifier.padding(horizontal = 16.dp, vertical = 4.dp)
    )
}

@Composable
private fun MissingEntry(slug: String) {
    Column(modifier = Modifier.padding(16.dp)) {
        Text("Entry not found", style = MaterialTheme.typography.titleLarge)
        Spacer(Modifier.height(8.dp))
        Text(
            text = "No entry with slug \"$slug\" is in the bundled data. " +
                "It may exist in a newer data generation than the one " +
                "packaged with this build.",
            style = MaterialTheme.typography.bodyMedium,
            color = MaterialTheme.colorScheme.onSurfaceVariant
        )
    }
}
