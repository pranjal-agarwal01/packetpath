// Episode 21's pictures: the five clarifying questions, one small picture each (who and how many, what it
// must do, reads or writes, speed and downtime, how fresh). The hook is the empty first box you don't draw yet.
var CQ = (function () {
  var el = G.el;

  // a person: head and shoulders, s scales it (1 = full size)
  function person(parent, x, y, s, cls) {
    var g = el("g", {}, parent);
    el("circle", { cx: x, cy: y - 16 * s, r: 14 * s, class: (cls || "cq-p") + "-h" }, g);
    el("path", { d: "M" + (x - 28 * s) + " " + (y + 26 * s) + "Q" + x + " " + (y - 6 * s) + " " + (x + 28 * s) + " " + (y + 26 * s),
      class: (cls || "cq-p") + "-b" }, g);
    return g;
  }
  function crowd(parent, cx, cy, cols, rows, gap) {
    var g = el("g", {}, parent);
    for (var r = 0; r < rows; r++) for (var c = 0; c < cols; c++)
      person(g, cx + (c - (cols - 1) / 2) * gap, cy + (r - (rows - 1) / 2) * gap, 0.42, "cq-s");
    return g;
  }
  function tile(parent, cx, cy, w, h, label, cls) {
    var g = el("g", {}, parent);
    el("rect", { x: cx - w / 2, y: cy - h / 2, width: w, height: h, rx: 12, class: cls || "card-fg" }, g);
    el("text", { x: cx, y: cy + 10, class: "lab-fg mid" }, g).textContent = label;
    return g;
  }
  function check(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", {}, g);
    el("circle", { r: 18, class: "chk-c" }, i);
    el("path", { d: "M-7 0.5L-2 6L7.5 -5.5", class: "chk-m" }, i);
    return i;
  }
  function cross(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", {}, g);
    el("circle", { r: 18, class: "x-c" }, i);
    el("path", { d: "M-7 -7L7 7M7 -7L-7 7", class: "x-m" }, i);
    return i;
  }
  // a horizontal meter: track plus a fill rect that grows to frac of the width
  function meter(parent, x, y, w, frac) {
    var g = el("g", {}, parent);
    el("rect", { x: x, y: y - 14, width: w, height: 28, rx: 14, class: "cq-trk" }, g);
    g.fill = el("rect", { x: x, y: y - 14, width: 0, height: 28, rx: 14, class: "cq-fill" }, g);
    g.to = Math.max(28, w * frac);
    return g;
  }
  function grow(tl, m, t) {
    tl.fromTo(m.fill, { attr: { width: 0 } }, { attr: { width: m.to }, duration: 0.6, ease: "power2.out", immediateRender: false }, t);
  }
  function at(t) { return Math.max(0.05, t); }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, at(t));
  }
  function popIn(tl, node, t) {
    tl.fromTo(node, { opacity: 0, scale: 0.4, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, at(t));
  }
  function pulse(tl, node, t, s) {
    s = s || 1.1;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, at(t));
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, at(t) + 0.15);
  }
  // swap one label for another in place (both drawn, one fades out as the other fades in)
  function swap(tl, a, b, t) {
    tl.fromTo(a, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, at(t));
    tl.fromTo(b, { opacity: 0 }, { opacity: 1, duration: 0.25 }, at(t) + 0.05);
  }
  return { person: person, crowd: crowd, tile: tile, check: check, cross: cross, meter: meter, grow: grow, at: at,
    pop: pop, popIn: popIn, pulse: pulse, swap: swap };
})();
