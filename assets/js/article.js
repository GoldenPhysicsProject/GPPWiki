/* Statement article (article.html?slug=…) and article index (no slug). */
(function () {
  "use strict";
  var G = window.GPPWiki, root = document.getElementById("article-root");
  var slug = new URLSearchParams(location.search).get("slug");

  function depList(data, slugs, emptyText) {
    if (!slugs.length) return '<p class="muted">' + emptyText + "</p>";
    return '<ul class="dep-list">' + slugs.map(function (s) {
      var e = data.bySlug[s];
      if (!e) return '<li><span class="mono">' + G.esc(s) + '</span><span class="m">This entry is not in the loaded data.</span></li>';
      return '<li><a href="' + G.articleUrl(e.slug) + '">' + G.esc(e.title) + "</a> " + G.badge(e.status) +
        " " + G.provenanceBadge(e) +
        '<span class="m mono">' + G.esc(e.name) + " · " + G.esc(e.module) + "</span></li>";
    }).join("") + "</ul>";
  }

  Promise.all([G.loadData(), slug ? G.loadEntry(slug) : null])
    .then(function (loaded) {
    var data = loaded[0];
    if (!slug) { /* index */
      document.title = "All statements — GPPWiki";
      root.innerHTML = '<p class="eyebrow">Encyclopedia</p><h1>All statements</h1>' +
        '<p class="lede">' + data.entries.length + ' entries in the loaded data. ' +
        'The reader can filter the entries by topic, status, or provenance, or search from the header, and aliases, authors, and citations are indexed as well.</p>' +
        '<div class="filters"><label>Topic<select id="f-topic"><option value="">All topics</option>' +
        data.topics.map(function (t) { return "<option>" + G.esc(t.name) + "</option>"; }).join("") +
        '</select></label><label>Status<select id="f-status"><option value="">All statuses</option>' +
        "<option>proved</option><option>definition</option><option>stub</option><option>open</option></select></label>" +
        '<label>Provenance<select id="f-provenance"><option value="">All provenance</option>' +
        (function () { var counts = G.provenanceCounts(data.entries);
          return G.PROVENANCE_ORDER.map(function (l) {
            return '<option value="' + l + '">' + G.esc(G.provenanceText(l)) +
              " (" + counts[l] + ")</option>"; }).join(""); })() +
        "</select></label></div>" +
        '<ul class="entry-list" id="entry-list"></ul>';
      var list = document.getElementById("entry-list");
      function render() {
        var t = document.getElementById("f-topic").value;
        var s = document.getElementById("f-status").value;
        var pv = document.getElementById("f-provenance").value;
        var rows = data.entries.filter(function (e) {
          return (!t || e.topic === t) && (!s || e.status === s) &&
                 (!pv || e.provenance_label === pv);
        });
        list.innerHTML = rows.map(function (e) {
          return '<li><a class="t" href="' + G.articleUrl(e.slug) + '">' + G.esc(e.title) + "</a>" +
            '<span class="m">' + G.esc(e.kind) + " · " + G.esc(e.module) + " · " + G.esc(e.topic) +
            (e.authors.length ? " · " + G.esc(e.authors.join(", ")) : "") + "</span>" +
            G.provenanceBadge(e) + G.badge(e.status) + "</li>";
        }).join("") || '<li class="muted">No entries match.</li>';
      }
      document.getElementById("f-topic").addEventListener("change", render);
      document.getElementById("f-status").addEventListener("change", render);
      document.getElementById("f-provenance").addEventListener("change", render);
      render();
      return;
    }

    var e = loaded[1] || data.bySlug[slug];
    if (!e) {
      root.innerHTML = '<div class="error"><h1>Entry not found</h1><p>No entry with slug ' +
        '<span class="mono">' + G.esc(slug) + '</span> in the loaded data.</p>' +
        '<p><a class="btn" href="article.html">Browse all statements</a></p></div>';
      return;
    }
    document.title = e.title + " — GPPWiki";
    var pinned = e.pinned_commit || data.pinnedCommit || "not pinned in data";
    function paras(text) {
      return text.split(/\n\n+/).map(function (p) { return "<p>" + G.esc(p) + "</p>"; }).join("");
    }
    var parts = G.explanationParts(e);
    var explanation;
    if (parts.what || parts.does) {
      explanation = (parts.what ? "<h2>What it is</h2>" + paras(parts.what) : "") +
                    (parts.does ? "<h2>What it does</h2>" + paras(parts.does) : "") +
                    (parts.plain ? "<h2>Explanation</h2>" + paras(parts.plain) : "");
    } else if (parts.plain) {
      explanation = "<h2>Explanation</h2>" + paras(parts.plain);
    } else {
      explanation = "<h2>Explanation</h2>" +
        '<p class="muted">The explanation has not yet been written for this entry. The statement, ' +
        "docstring, and dependency links above and below are the record as extracted. " +
        "This section is where the encyclopedia explanation will stand.</p>";
    }
    var byline = (e.authors.length
        ? '<p class="byline">By ' + G.esc(e.authors.join(", ")) + "</p>" : "") +
      (e.aliases.length
        ? '<p class="aliases">Also known as: ' + e.aliases.map(function (a) {
            return '<a class="chip" href="search.html?q=' + encodeURIComponent(a) + '">' +
              G.esc(a) + "</a>"; }).join(" ") + "</p>" : "");
    var unaudited = e.provenance_label === "unclassified-audit-pending";
    var provenanceSection = '<div class="callout prov-note' +
      (unaudited ? " unaudited" : "") + '"><p>' + G.provenanceBadge(e) +
      ' <span class="mono small muted">' + G.esc(e.provenance_label) + "</span></p>" +
      (e.provenance_note ? "<p>" + G.esc(e.provenance_note) + "</p>"
        : unaudited
          ? '<p class="muted">This entry has not yet been audited for provenance. ' +
            "It is shown in its generated, draft state: treat its origin as " +
            "unclassified until the audit records where the result comes from.</p>"
          : '<p class="muted">No provenance note is recorded for this entry.</p>') + "</div>";
    var citationsSection = e.citations.length
      ? "<h2>Citations</h2>" + '<ul class="citations">' +
        e.citations.map(G.citationHtml).join("") + "</ul>"
      : "";
    root.innerHTML =
      '<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">GPPWiki</a> / ' +
      '<a href="search.html?topic=' + encodeURIComponent(e.topic) + '">' + G.esc(e.topic) + "</a> / " +
      '<a href="' + G.moduleUrl(e.module) + '">' + G.esc(e.module) + "</a></nav>" +
      '<div class="article-head"><p class="eyebrow">' + G.esc(e.kind) + " · " + G.esc(e.topic) + "</p>" +
      "<h1>" + G.esc(e.title) + "</h1>" +
      '<p class="name">' + G.esc(e.name) + "</p>" + byline + "<p>" + G.badge(e.status) +
      " " + G.provenanceBadge(e) +
      (unaudited ? ' <span class="badge draft">Generated entry, and the audit is pending</span>' : "") +
      ' <span class="chip">entry state: ' + G.esc(e.entry_state || e.status) + "</span></p></div>" +
      provenanceSection +
      '<div class="meta-grid">' +
      '<div><div class="k">Module</div><a class="mono" href="' + G.moduleUrl(e.module) + '">' + G.esc(e.module) + "</a></div>" +
      '<div><div class="k">Topic</div>' + G.esc(e.topic) + "</div>" +
      '<div><div class="k">Provenance</div>' + G.esc(G.provenanceText(e.provenance_label)) + "</div>" +
      (e.authors.length ? '<div><div class="k">Authors</div>' + G.esc(e.authors.join(", ")) + "</div>" : "") +
      (e.aliases.length ? '<div><div class="k">Aliases</div>' + G.esc(e.aliases.join("; ")) + "</div>" : "") +
      '<div><div class="k">Pinned commit</div><span class="mono">' + G.esc(pinned) + "</span></div>" +
      '<div><div class="k">Source</div>' + (e.source_url
        ? '<a href="' + G.esc(e.source_url) + '" rel="noopener">View source</a>' : "—") + "</div></div>" +
      '<div class="code-head"><span>Statement (Lean)</span>' +
      '<button class="copy-btn" id="copy-stmt" type="button">Copy</button></div>' +
      '<pre class="code" id="statement">' + G.esc(e.statement || "(statement not in loaded data)") + "</pre>" +
      (e.docstring ? "<h2>Docstring</h2><p>" + G.esc(e.docstring) + "</p>" : "") +
      explanation + G.figuresHtml(e) + citationsSection +
      '<div class="two-col"><section><h2>Dependencies</h2>' +
      depList(data, e.dependencies, "No dependencies recorded for this entry.") +
      "</section><section><h2>Dependents</h2>" +
      depList(data, e.dependents, "Nothing in the loaded data depends on this entry yet.") +
      "</section></div>" +
      '<hr class="rule"><p class="small muted">The status <strong>proved</strong> means that the statement is kernel-checked in GPPVerify. ' +
      "The status <strong>stub</strong> means that the statement is present and the proof or the full statement is pending. " +
      "The status <strong>open</strong> means that the item is a named obligation that has not yet been built. " +
      "Provenance states where the result comes from. The result is GPP-native, formalized from " +
      "known work, imported, classical, or still unclassified pending audit. " +
      '<a href="graph.html?focus=' + encodeURIComponent(e.slug) + '">See this entry in the dependency web</a>.</p>';

    var btn = document.getElementById("copy-stmt");
    if (btn && navigator.clipboard) {
      btn.addEventListener("click", function () {
        navigator.clipboard.writeText(e.statement || "").then(function () {
          btn.textContent = "Copied";
          setTimeout(function () { btn.textContent = "Copy"; }, 1600);
        });
      });
    }
  }).catch(function (err) {
    root.innerHTML = '<div class="error"><h1>Data failed to load</h1><p>' + G.esc(err.message) +
      "</p><p>The site must be served over HTTP, as README.md describes.</p></div>";
  });
})();
