// Episode 14's picture: one 45-minute bar, split into the five parts of the interview. Each step fills
// its own slice of the bar and shows one small picture of what to do in it.
var IP = (function () {
  var el = G.el;
  var X0 = 160, X1 = 920, H = 26;
  var SEG = [[0, 5], [5, 10], [10, 20], [20, 40], [40, 45]];
  function mx(m) { return X0 + (X1 - X0) * m / 45; }

  // the bar at height y: track, ticks and minute labels; slices before `cur` filled grey.
  // Returns the group, plus `on` (the current slice's fill, width 0 until it fills) when cur >= 0.
  function bar(parent, y, cur, o) {
    o = o || {};
    var g = el("g", {}, parent);
    if (!o.bare) {
      el("text", { x: X0, y: y - 24, class: "lab" }, g).textContent = "ONE PLAN THAT WORKS";
      el("text", { x: X1, y: y - 24, class: "lab end" }, g).textContent = "45 MIN";
    }
    el("rect", { x: X0, y: y, width: X1 - X0, height: H, rx: 6, class: "trk" }, g);
    SEG.forEach(function (s, i) {
      if (i < cur) el("rect", { x: mx(s[0]) + 3, y: y + 3, width: mx(s[1]) - mx(s[0]) - 6, height: H - 6, rx: 3, class: "seg-past" }, g);
    });
    [0, 5, 10, 20, 40, 45].forEach(function (m) {
      el("path", { d: "M" + mx(m).toFixed(1) + " " + (y - 6) + "V" + (y + H + 6), class: "tk" }, g);
      el("text", { x: mx(m).toFixed(1), y: y + H + 40, class: "tk-t mid" }, g).textContent = m;
    });
    if (cur >= 0) {
      var s = SEG[cur];
      g.on = el("rect", { x: mx(s[0]) + 3, y: y + 3, width: 0, height: H - 6, rx: 3, class: "seg-on" }, g);
      g.w = mx(s[1]) - mx(s[0]) - 6;
    }
    return g;
  }
  function fill(tl, b, t) {
    tl.fromTo(b.on, { attr: { width: 0 } }, { attr: { width: b.w }, duration: 0.6, ease: "power2.inOut", immediateRender: false }, t);
  }
  // a dashed outline around one slice (the hook's "first five")
  function outline(parent, y, k) {
    var s = SEG[k];
    return el("rect", { x: mx(s[0]) - 4, y: y - 8, width: mx(s[1]) - mx(s[0]) + 8, height: H + 16, rx: 8, class: "seg-hl" }, parent);
  }
  // a labelled box for the high-level design
  function card(parent, cx, cy, w, label) {
    var g = el("g", {}, parent);
    el("rect", { x: cx - w / 2, y: cy - 37, width: w, height: 74, rx: 10, class: "card-fg" }, g);
    el("text", { x: cx, y: cy + 10, class: "bx-t" }, g).textContent = label;
    g.box = [cx - w / 2, cy - 37, w, 74];
    return g;
  }
  function arrow(parent, a, b) {
    var g = el("g", {}, parent);
    g.line = el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: "ln-fg" }, g);
    g.head = G.arrowHead(g, b[0], b[1], Math.atan2(b[1] - a[1], b[0] - a[0]));
    return g;
  }
  // the four boxes of a first design: client -> server -> database / cache
  var BOX = { client: [230, 1290, 170, "CLIENT"], server: [490, 1290, 170, "SERVER"],
    db: [800, 1235, 210, "DATABASE"], cache: [800, 1365, 170, "CACHE"] };
  function design(parent) {
    var g = el("g", {}, parent), lines = el("g", {}, g), b = {};
    Object.keys(BOX).forEach(function (k) { var v = BOX[k]; b[k] = card(g, v[0], v[1], v[2], v[3]); });
    b.a1 = arrow(lines, [318, 1290], [400, 1290]);
    b.a2 = arrow(lines, [578, 1272], [690, 1245]);
    b.a3 = arrow(lines, [578, 1308], [710, 1355]);
    g.b = b;
    return g;
  }
  function focus(parent, k) {
    var v = BOX[k];
    return el("rect", { x: v[0] - v[2] / 2 - 14, y: v[1] - 51, width: v[2] + 28, height: 102, rx: 16, class: "focus" }, parent);
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, t);
  }
  function pulse(tl, node, t, s) {
    s = s || 1.1;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  return { bar: bar, fill: fill, outline: outline, card: card, arrow: arrow, design: design, focus: focus,
    pop: pop, pulse: pulse, BOX: BOX };
})();
