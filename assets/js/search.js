/* Full search page: search.html?q=… and topic browse search.html?topic=…
   Both modes filter by status and provenance (?status=…&provenance=…).
   The index covers aliases, authors, citations, provenance, explanation
   text, and producer search_text — see searchIndex in app.js. */
(function () {
  "use strict";
  var G = window.GPPWiki, root = document.getElementById("search-root");
  var params = new URLSearchParams(location.search);
  var q = params.get("q") || "", topic = params.get("topic") || "";
  var status = params.get("status") || "";
  var provenance = params.get("provenance") || "";
  if (["proved", "stub", "open", "definition"].indexOf(status) < 0) status = "";
  if (G.PROVENANCE_ORDER.indexOf(provenance) < 0) provenance = "";

  G.loadData().then(function (data) {
    var idx = G.searchIndex(data);
    var counts = G.provenanceCounts(data.entries);
    var head, baseRows;
    if (topic) {
      document.title = topic + " — GPPWiki";
      var t = data.topics.filter(function (x) { return x.name === topic; })[0];
      head = '<p class="eyebrow">Topic</p><h1>' + G.esc(topic) + "</h1>" +
        (t && t.description ? '<p class="lede">' + G.esc(t.description) + "</p>" : "");
      baseRows = data.entries.filter(function (e) { return e.topic === topic; })
        .map(function (e) {
          return { title: e.title, url: G.articleUrl(e.slug), type: "entry",
                   status: e.status, provenance: e.provenance_label,
                   meta: e.kind + " · " + e.module + " · " + e.status + " · " +
                         G.provenanceText(e.provenance_label) +
                         (e.authors.length ? " · " + e.authors.join(", ") : "") };
        });
    } else {
      document.title = (q ? "Search: " + q : "Search") + " — GPPWiki";
      head = '<p class="eyebrow">Search</p><h1>Search the encyclopedia</h1>' +
        '<p class="lede">Statements, modules, and concepts — by title, alias, ' +
        "author, citation, provenance, or any word in the entry text.</p>";
      /* A filter on its own browses that set (the home provenance cards
         link here with only ?provenance=…). */
      baseRows = q ? G.runSearch(idx, q, 500)
        : (status || provenance) ? idx.filter(function (r) { return r.type === "entry"; })
        : [];
    }

    function option(value, label, selected) {
      return '<option value="' + G.esc(value) + '"' +
        (value === selected ? " selected" : "") + ">" + G.esc(label) + "</option>";
    }
    var filtersHtml =
      '<form class="filters" id="search-form" role="search">' +
      (topic ? "" :
        '<label>Query<input id="search-input" type="search" value="' + G.esc(q) +
        '" placeholder="Statement, alias, author, citation…" autocomplete="off"></label>') +
      '<label>Status<select id="f-status">' +
        option("", "All statuses", status) +
        ["proved", "definition", "stub", "open"].map(function (s) { return option(s, s, status); }).join("") +
      "</select></label>" +
      '<label>Provenance<select id="f-provenance">' +
        option("", "All provenance", provenance) +
        G.PROVENANCE_ORDER.map(function (l) {
          return option(l, G.provenanceText(l) + " (" + counts[l] + ")", provenance);
        }).join("") +
      "</select></label>" +
      (topic ? "" : '<button class="btn" type="submit">Search</button>') +
      "</form>" +
      '<p class="muted" id="search-count" aria-live="polite"></p>';

    root.innerHTML = head + filtersHtml + '<ul class="entry-list" id="results"></ul>';
    var list = document.getElementById("results");
    var count = document.getElementById("search-count");

    function render() {
      var rows = G.filterSearchResults(baseRows,
        { status: status, provenance: provenance });
      list.innerHTML = rows.length ? rows.map(function (r) {
        return '<li><a class="t" href="' + G.esc(r.url) + '">' + G.esc(r.title) + "</a>" +
          '<span class="m">' + G.esc(r.meta) + "</span>" +
          (r.provenance ? G.provenanceBadge(r.provenance) : "") +
          (r.status ? G.badge(r.status) : "") + "</li>";
      }).join("")
      : '<li class="muted">' + (q || topic || status || provenance
          ? "No matches in the loaded data for this query and filter combination."
          : "The reader can type a query, because statements, modules, and concepts are all indexed, " +
            "and aliases, authors, and citations are included in the index.") + "</li>";
      var what = topic ? ' in topic "' + topic + '"'
        : q ? ' for "' + q + '"'
        : (status || provenance) ? " in this filtered set" : "";
      var filt = [status, provenance ? G.provenanceText(provenance) : ""]
        .filter(Boolean).join(", ");
      count.textContent = (q || topic || status || provenance)
        ? rows.length + (rows.length === 1 ? " result" : " results") + what +
          (filt ? " · filtered: " + filt : "")
        : "";
    }
    render();

    function syncUrl() {
      var p = new URLSearchParams();
      if (topic) p.set("topic", topic);
      else if (q) p.set("q", q);
      if (status) p.set("status", status);
      if (provenance) p.set("provenance", provenance);
      history.replaceState(null, "", "search.html" +
        (p.toString() ? "?" + p.toString() : ""));
    }
    document.getElementById("f-status").addEventListener("change", function (ev) {
      status = ev.target.value; render(); syncUrl();
    });
    document.getElementById("f-provenance").addEventListener("change", function (ev) {
      provenance = ev.target.value; render(); syncUrl();
    });
    var form = document.getElementById("search-form");
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var input = document.getElementById("search-input");
      var v = input ? input.value.trim() : q;
      var p = new URLSearchParams();
      if (v) p.set("q", v);
      if (status) p.set("status", status);
      if (provenance) p.set("provenance", provenance);
      location.href = "search.html" + (p.toString() ? "?" + p.toString() : "");
    });
  }).catch(function (err) {
    root.innerHTML = '<div class="error"><h1>Data failed to load</h1><p>' + G.esc(err.message) + "</p></div>";
  });
})();
