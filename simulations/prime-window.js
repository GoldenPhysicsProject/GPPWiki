/* Prime-window and sewing explorer. All numbers come from sim-core.js. */
(function () {
  "use strict";
  var UI = window.GppSimUI;
  var state = { L: GppSim.PRIME_WINDOW_RANGES.L.initial, prime: 2 };

  var lagCanvas = document.getElementById("lag-plane");
  var cosCanvas = document.getElementById("cos-plane");
  var verdict = document.getElementById("window-verdict");
  var primeBody = document.getElementById("prime-body");

  var lControl = UI.bindControl(
    document.getElementById("l-range"), document.getElementById("l-number"),
    function (value) { state.L = value; render(); });

  document.querySelectorAll("[data-prime]").forEach(function (button) {
    button.addEventListener("click", function () {
      state.prime = parseInt(button.getAttribute("data-prime"), 10);
      document.querySelectorAll("[data-prime]").forEach(function (other) {
        other.setAttribute("aria-pressed", other === button ? "true" : "false");
      });
      render();
    });
  });

  /* Lag panel: horizontal axis is the lag v from 0 to 3, and the vertical
   * axis is the normalised rectangular-window overlap max(0, 1 - v/L),
   * which runs from 1 at lag zero to 0 at lag L and stays at 0 beyond. */
  function drawLagPanel(rows) {
    var view = UI.prepare(lagCanvas);
    var ctx = view.ctx, W = view.width, H = view.height, c = view.colors;
    var left = 44, right = W - 18, top = 26, bottom = H - 38;
    function x(v) { return left + (v / 3) * (right - left); }
    function y(overlap) { return bottom - overlap * (bottom - top); }
    [0, 0.5, 1].forEach(function (overlap) {
      UI.line(ctx, left, y(overlap), right, y(overlap), c.border, 1);
      UI.label(ctx, UI.fmt(overlap, 1), left - 6, y(overlap), c, "right");
    });
    [0, 1, 2, 3].forEach(function (v) {
      UI.line(ctx, x(v), top, x(v), bottom, c.border, 1);
      UI.label(ctx, "v=" + v, x(v), bottom + 14, c, "center");
    });
    /* The overlap curve itself, sampled from the exact formula. */
    ctx.save();
    ctx.strokeStyle = c.text;
    ctx.lineWidth = 2;
    ctx.beginPath();
    for (var i = 0; i <= 300; i += 1) {
      var v = (i / 300) * 3;
      var px = x(v), py = y(GppSim.overlapFraction(v, state.L));
      if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
    }
    ctx.stroke();
    ctx.restore();
    /* The window edge at v = L is the gold line, and it is also labelled. */
    UI.line(ctx, x(state.L), top, x(state.L), bottom, c.gold, 2);
    UI.label(ctx, "v = L = " + UI.fmt(state.L, 2), x(state.L) + (state.L > 2.4 ? -6 : 6), top + 8, c, state.L > 2.4 ? "right" : "left");
    UI.label(ctx, "overlap", left, top - 12, c, "left");
    rows.forEach(function (row) {
      var px = x(row.lag), py = y(row.overlap);
      UI.line(ctx, px, bottom, px, py, c.muted, 1, [4, 4]);
      if (row.visible) UI.point(ctx, px, py, 5, c.text, c.gold);
      else UI.point(ctx, px, py, 5, null, c.muted);
      UI.label(ctx, "log " + row.prime, px, bottom + 28, c, "center");
    });
  }

  /* Cosine panel: cos(v r) for the selected prime lag v, over r from 0 to
   * 20, scaled by the overlap fraction at that lag. The cosine is exact,
   * and the scaling is the rectangular-window overlap stated on the page. */
  function drawCosPanel(row) {
    var view = UI.prepare(cosCanvas);
    var ctx = view.ctx, W = view.width, H = view.height, c = view.colors;
    var left = 44, right = W - 18, top = 26, bottom = H - 38, mid = (top + bottom) / 2;
    function x(r) { return left + (r / 20) * (right - left); }
    function y(value) { return mid - value * (bottom - top) / 2; }
    [-1, 0, 1].forEach(function (value) {
      UI.line(ctx, left, y(value), right, y(value), c.border, 1);
      UI.label(ctx, UI.fmt(value, 0), left - 6, y(value), c, "right");
    });
    [0, 5, 10, 15, 20].forEach(function (r) {
      UI.label(ctx, "r=" + r, x(r), bottom + 14, c, "center");
    });
    ctx.save();
    ctx.strokeStyle = c.text;
    ctx.lineWidth = 2;
    ctx.beginPath();
    for (var i = 0; i <= 600; i += 1) {
      var r = (i / 600) * 20;
      var px = x(r), py = y(row.overlap * GppSim.cosTerm(row.lag, r));
      if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
    }
    ctx.stroke();
    ctx.restore();
    UI.label(ctx,
      "overlap × cos(log " + row.prime + " × r), overlap = " + UI.fmt(row.overlap, 4),
      left, top - 12, c, "left");
    if (!row.visible) {
      UI.label(ctx, "The overlap is zero, so the term is invisible in this window.",
        (left + right) / 2, mid - 18, c, "center");
    }
  }

  function render() {
    var rows = GppSim.primeWindowState(state.L);
    var selected = rows.filter(function (row) { return row.prime === state.prime; })[0];
    drawLagPanel(rows);
    drawCosPanel(selected);

    document.getElementById("read-l").textContent = UI.fmt(state.L, 2);
    document.getElementById("read-a2").textContent = UI.fmt(GppSim.A2, 10);
    var visiblePrimes = rows.filter(function (row) { return row.visible; })
      .map(function (row) { return row.prime; });
    verdict.textContent = visiblePrimes.length
      ? "At window length L = " + UI.fmt(state.L, 2) + ", the prime lags inside the " +
        "window are those of the primes " + visiblePrimes.join(", ") +
        ", because each of those lags log p is strictly less than L. Every prime lag at " +
        "or beyond L has zero overlap with the window and is invisible in it."
      : "At window length L = " + UI.fmt(state.L, 2) + ", no prime lag shown here lies " +
        "inside the window, because even log 2 is at or beyond L. Each term therefore has " +
        "zero overlap with the window and is invisible in it.";

    primeBody.innerHTML = "";
    rows.forEach(function (row) {
      var tr = document.createElement("tr");
      ["Prime " + row.prime,
       "log " + row.prime + " = " + UI.fmt(row.lag, 10),
       UI.fmt(row.overlap, 6),
       row.visible ? "visible, because log " + row.prime + " < L"
                   : "invisible, because log " + row.prime + " ≥ L"
      ].forEach(function (text, index) {
        var cell = document.createElement("td");
        if (index === 1 || index === 2) cell.className = "num";
        cell.textContent = text;
        tr.appendChild(cell);
      });
      primeBody.appendChild(tr);
    });

    lagCanvas.setAttribute("aria-label",
      "The normalised window overlap against lag v, at window length L = " +
      UI.fmt(state.L, 2) + ". The overlap falls in a straight line from 1 at lag zero " +
      "to 0 at lag L, and it is zero beyond L. The prime lags log 2, log 3, and log 5 " +
      "are marked on the lag axis.");
    cosCanvas.setAttribute("aria-label",
      "The cosine term for the prime " + selected.prime + ", scaled by its window " +
      "overlap of " + UI.fmt(selected.overlap, 4) + ", drawn over r from 0 to 20. " +
      (selected.visible
        ? "The term is visible in this window."
        : "The overlap is zero, so the term is invisible in this window."));
  }

  document.querySelectorAll("[data-preset-l]").forEach(function (button) {
    button.addEventListener("click", function () {
      lControl.set(parseFloat(button.getAttribute("data-preset-l")));
    });
  });

  UI.onRedrawNeeded(render);
  render();
})();
