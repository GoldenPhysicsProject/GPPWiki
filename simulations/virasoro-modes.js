/* Virasoro mode explorer. All numbers come from sim-core.js. */
(function () {
  "use strict";
  var UI = window.GppSimUI;
  var state = { tau: GppSim.VIRASORO_RANGES.tau.initial };

  var kappaCanvas = document.getElementById("kappa-plane");
  var curveCanvas = document.getElementById("curve-plane");
  var verdict = document.getElementById("virasoro-verdict");

  var tauControl = UI.bindControl(
    document.getElementById("tau-range"), document.getElementById("tau-number"),
    function (value) { state.tau = value; render(); });

  /* Kappa panel: the vertical line Re kappa = 1/2, with kappa = 1/2 + i tau
   * and its shadow 1 - kappa = 1/2 - i tau. The vertical axis runs from
   * -5 to 5 so that both points are always inside the panel. */
  function drawKappaPanel(modes) {
    var view = UI.prepare(kappaCanvas);
    var ctx = view.ctx, W = view.width, H = view.height, c = view.colors;
    var cx = W / 2, top = 30, bottom = H - 30;
    function y(im) { return (top + bottom) / 2 - (im / 5) * ((bottom - top) / 2); }
    [-5, -2.5, 0, 2.5, 5].forEach(function (im) {
      UI.line(ctx, 40, y(im), W - 20, y(im), c.border, 1);
      UI.label(ctx, UI.fmt(im, 1), 34, y(im), c, "right");
    });
    UI.line(ctx, cx, top, cx, bottom, c.gold, 2);
    UI.label(ctx, "Re κ = 1/2", cx + 8, top + 6, c, "left");
    UI.label(ctx, "Im κ", 44, top - 14, c, "left");
    UI.point(ctx, cx, y(modes.kappaIm), 6, c.text, c.gold);
    UI.label(ctx, "κ = 1/2 + iτ", cx + 12, y(modes.kappaIm) + (modes.tau > 4.5 ? 14 : -10), c, "left");
    UI.point(ctx, cx, y(modes.shadowKappaIm), 5, null, c.text);
    UI.label(ctx, "1 − κ = 1/2 − iτ", cx + 12, y(modes.shadowKappaIm) + (modes.tau > 4.5 ? -14 : 12), c, "left");
    if (modes.tau === 0) {
      UI.label(ctx, "At τ = 0 the two points coincide at κ = 1/2.",
        cx, y(0) + 26, c, "center");
    }
  }

  /* Curve panel: c = 1 + 12 tau^2 and h = 1/4 + tau^2 against tau from 0
   * to 5. The two curves have different ranges, c reaching 301 and h
   * reaching 25.25, so each is drawn against its own labelled axis and the
   * panel note states that the vertical scales differ. */
  function drawCurvePanel(modes) {
    var view = UI.prepare(curveCanvas);
    var ctx = view.ctx, W = view.width, H = view.height, c = view.colors;
    var left = 52, right = W - 52, top = 30, bottom = H - 38;
    function x(tau) { return left + (tau / 5) * (right - left); }
    function yC(value) { return bottom - ((value - 1) / 300) * (bottom - top); }
    function yH(value) { return bottom - ((value - 0.25) / 25) * (bottom - top); }
    [0, 1, 2, 3, 4, 5].forEach(function (tau) {
      UI.line(ctx, x(tau), top, x(tau), bottom, c.border, 1);
      UI.label(ctx, "τ=" + tau, x(tau), bottom + 14, c, "center");
    });
    [1, 76, 151, 226, 301].forEach(function (value) {
      UI.label(ctx, "c=" + value, left - 6, yC(value), c, "right");
    });
    [0.25, 6.5, 12.75, 19, 25.25].forEach(function (value) {
      UI.label(ctx, "h=" + UI.fmt(value, 2), right + 6, yH(value), c, "left");
    });
    function curve(fn, yFn, color, width) {
      ctx.save();
      ctx.strokeStyle = color;
      ctx.lineWidth = width;
      ctx.beginPath();
      for (var i = 0; i <= 250; i += 1) {
        var tau = (i / 250) * 5;
        var px = x(tau), py = yFn(fn(tau));
        if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }
      ctx.stroke();
      ctx.restore();
    }
    curve(function (tau) { return GppSim.virasoroModes(tau).c; }, yC, c.gold, 2);
    curve(function (tau) { return GppSim.virasoroModes(tau).h; }, yH, c.text, 2);
    UI.line(ctx, x(modes.tau), top, x(modes.tau), bottom, c.muted, 1, [4, 4]);
    UI.point(ctx, x(modes.tau), yC(modes.c), 5, c.text, c.gold);
    UI.point(ctx, x(modes.tau), yH(modes.h), 5, null, c.text);
    UI.label(ctx, "c = 1 + 12τ²", left, top - 14, c, "left");
    UI.label(ctx, "h = 1/4 + τ²", right, top - 14, c, "right");
  }

  function render() {
    var modes = GppSim.virasoroModes(state.tau);
    drawKappaPanel(modes);
    drawCurvePanel(modes);

    document.getElementById("read-tau").textContent = UI.fmt(modes.tau, 2);
    document.getElementById("read-shadow-tau").textContent = UI.fmt(modes.shadowTau, 2);
    document.getElementById("read-c").textContent = UI.fmt(modes.c, 4);
    document.getElementById("read-h").textContent = UI.fmt(modes.h, 4);
    document.getElementById("read-kappa").textContent =
      UI.fmtComplex(modes.kappaRe, modes.kappaIm);
    document.getElementById("read-shadow-kappa").textContent =
      UI.fmtComplex(modes.shadowKappaRe, modes.shadowKappaIm);
    verdict.textContent =
      "At τ = " + UI.fmt(modes.tau, 2) + ", the central charge is c = " +
      UI.fmt(modes.c, 4) + " and the weight is h = " + UI.fmt(modes.h, 4) +
      ". The shadow parameter −τ gives the same c and the same h, and it sends " +
      "κ = 1/2 + iτ to 1 − κ = 1/2 − iτ.";

    kappaCanvas.setAttribute("aria-label",
      "The kappa plane. The point kappa is " +
      UI.fmtComplex(modes.kappaRe, modes.kappaIm) +
      " on the line Re kappa = 1/2, and its shadow is " +
      UI.fmtComplex(modes.shadowKappaRe, modes.shadowKappaIm) + ".");
    curveCanvas.setAttribute("aria-label",
      "The curves c = 1 + 12 tau squared and h = 1/4 + tau squared against tau from " +
      "0 to 5, each against its own labelled axis. At tau = " + UI.fmt(modes.tau, 2) +
      ", c is " + UI.fmt(modes.c, 4) + " and h is " + UI.fmt(modes.h, 4) + ".");
  }

  document.querySelectorAll("[data-preset-tau]").forEach(function (button) {
    button.addEventListener("click", function () {
      tauControl.set(parseFloat(button.getAttribute("data-preset-tau")));
    });
  });

  UI.onRedrawNeeded(render);
  render();
})();
