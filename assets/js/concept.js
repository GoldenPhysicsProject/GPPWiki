/* Concept index and data-driven concept article template
   (concept.html?slug=…). The three flagship concepts also exist as static
   pages under concepts/ so they render without data. */
(function () {
  "use strict";
  var G = window.GPPWiki, root = document.getElementById("concept-root");
  var slug = new URLSearchParams(location.search).get("slug");

  G.loadData().then(function (data) {
    if (!slug) {
      document.title = "Concepts — GPPWiki";
      root.innerHTML = '<p class="eyebrow">Encyclopedia</p><h1>Concepts</h1>' +
        '<p class="lede">This page states plainly the ideas from which the formalisation is built. ' +
        "Open items are labelled open.</p>" +
        '<div class="grid">' + data.concepts.map(function (c) {
          return '<article class="card"><h3><a href="' + G.conceptUrl(c) + '">' + G.esc(c.title) +
            "</a></h3><p>" + G.esc(c.summary || "") + '</p><p class="meta">Concept article</p></article>';
        }).join("") + "</div>";
      return;
    }
    var c = data.concepts.filter(function (x) { return x.slug === slug; })[0];
    if (!c) {
      root.innerHTML = '<div class="error"><h1>Concept not found</h1><p>No concept ' +
        '<span class="mono">' + G.esc(slug) + '</span> in the loaded data.</p>' +
        '<p><a class="btn" href="concept.html">Browse concepts</a></p></div>';
      return;
    }
    if (c.page) { location.replace(G.base + c.page); return; }
    document.title = c.title + " — GPPWiki";
    var body = (c.body || []).map(function (p) { return "<p>" + G.esc(p) + "</p>"; }).join("");
    var related = (c.related || []).map(function (s) { return data.bySlug[s]; }).filter(Boolean);
    root.innerHTML =
      '<nav class="crumbs"><a href="index.html">GPPWiki</a> / <a href="concept.html">Concepts</a></nav>' +
      '<p class="eyebrow">Concept</p><h1>' + G.esc(c.title) + "</h1>" +
      '<p class="lede">' + G.esc(c.summary || "") + "</p>" + body +
      G.figuresHtml(c) +
      (related.length
        ? "<h2>Related entries</h2><ul class=\"dep-list\">" + related.map(function (e) {
            return '<li><a href="' + G.articleUrl(e.slug) + '">' + G.esc(e.title) + "</a> " +
              G.badge(e.status) + " " + G.provenanceBadge(e) +
              '<span class="m mono">' + G.esc(e.name) + "</span></li>";
          }).join("") + "</ul>"
        : "");
  }).catch(function (err) {
    root.innerHTML = '<div class="error"><h1>Data failed to load</h1><p>' + G.esc(err.message) + "</p></div>";
  });
})();
