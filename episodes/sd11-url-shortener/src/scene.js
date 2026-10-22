// Episode 11's pictures: a long link, the shortener service, the 7-character code (a counter written in
// base 62), the key-value row that stores it, the redirect, and the cache in front of the store.
var US = (function () {
  var el = G.el;
  var CODE = "3wj9CjC", COUNTER = "#200,000,000,000";
  var LONG = "example.com/blog/2026/how-we-scaled-our-a…", LONG_S = "example.com/blog/2026/how…";

  function txt(parent, x, y, s, cls, o) {
    o = o || {};
    var t = el("text", { x: x, y: y, class: cls + (o.mid ? " mid" : "") }, parent);
    if (o.size) t.setAttribute("style", "font-size:" + o.size + "px");
    t.textContent = s;
    return t;
  }
  // a rounded card with one line of mono text (centred, or left-aligned with o.start)
  function card(parent, cx, cy, w, h, s, o) {
    o = o || {};
    var g = el("g", {}, parent), size = o.size || 30;
    el("rect", { x: cx - w / 2, y: cy - h / 2, width: w, height: h, rx: o.rx || 12, class: o.cls || "card-fg" }, g);
    g.t = txt(g, o.start ? cx - w / 2 + 22 : cx, cy + size * 0.36, s, o.tcls || "mono-fg", { size: size, mid: !o.start });
    return g;
  }
  function seg(parent, a, b, cls) {
    return el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: cls || "ln-dim" }, parent);
  }
  function arrow(parent, a, b, cls) {
    var g = el("g", {}, parent);
    seg(g, a, b, cls || "ln");
    G.arrowHead(g, b[0], b[1], Math.atan2(b[1] - a[1], b[0] - a[0]), cls || "ln");
    return g;
  }
  function box(parent, ox, oy, s, cls) {
    var g = el("g", cls ? { class: cls } : {}, parent);
    G.wire(g, G.box(G.iso({ ox: ox, oy: oy, k: 1 }), [-s / 2, 0, -s / 2], [s, s, s]), { fill: true });
    return g;
  }
  function service(parent, x, y, label) {
    var g = el("g", {}, parent);
    box(g, x, y, 90);
    txt(g, x, y + 76, label || "SHORTENER", "lab-fg", { mid: true });
    return g;
  }
  // a database cylinder: top ellipse at y, body height h
  function cyl(parent, cx, y, rx, ry, h, label) {
    var g = el("g", {}, parent);
    el("path", { d: "M" + (cx - rx) + " " + y + "V" + (y + h) + "A" + rx + " " + ry + " 0 0 0 " + (cx + rx) + " " + (y + h) + "V" + y + "Z", class: "cyl" }, g);
    [h / 3, 2 * h / 3].forEach(function (d) {
      el("path", { d: "M" + (cx - rx) + " " + (y + d) + "A" + rx + " " + ry + " 0 0 0 " + (cx + rx) + " " + (y + d), class: "cyl-band" }, g);
    });
    el("ellipse", { cx: cx, cy: y, rx: rx, ry: ry, class: "cyl-top" }, g);
    if (label) txt(g, cx, y + h + ry + 46, label, "lab-fg", { mid: true });
    return g;
  }
  // a browser window with an address line
  function browser(parent, cx, cy, w, h, s) {
    var g = el("g", {}, parent);
    el("rect", { x: cx - w / 2, y: cy - h / 2, width: w, height: h, rx: 12, class: "card-fg" }, g);
    el("path", { d: "M" + (cx - w / 2) + " " + (cy - h / 2 + 40) + "H" + (cx + w / 2), class: "ln" }, g);
    [0, 1, 2].forEach(function (k) { el("circle", { cx: cx - w / 2 + 24 + k * 20, cy: cy - h / 2 + 20, r: 5, class: "dotf" }, g); });
    g.t = txt(g, cx, cy + 26, s, "mono-fg", { size: 24, mid: true });
    return g;
  }
  function packet(parent) {
    var g = el("g", { opacity: 0 }, parent);
    G.solid(g, G.box(G.iso({ ox: 0, oy: 10, k: 1 }), [-10, 0, -10], [20, 20, 20]));
    return g;
  }
  // move a packet along points: legs = [[point, seconds], ...]; returns the end time
  function travel(tl, parent, start, legs, t) {
    var p = packet(parent), at = t, from = start;
    tl.fromTo(p, { x: from[0], y: from[1], opacity: 0 }, { opacity: 1, duration: 0.06, immediateRender: false }, at);
    legs.forEach(function (leg) {
      tl.fromTo(p, { x: from[0], y: from[1] }, { x: leg[0][0], y: leg[0][1], duration: leg[1], ease: "power1.inOut", immediateRender: false }, at);
      at += leg[1]; from = leg[0];
    });
    tl.fromTo(p, { opacity: 1 }, { opacity: 0, duration: 0.08, immediateRender: false }, at - 0.04);
    return at;
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.38, ease: "power3.out" }, t);
  }
  function pulse(tl, node, t, s) {
    s = s || 1.1;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  return { txt: txt, card: card, seg: seg, arrow: arrow, box: box, service: service, cyl: cyl, browser: browser,
    packet: packet, travel: travel, pop: pop, pulse: pulse, CODE: CODE, COUNTER: COUNTER, LONG: LONG, LONG_S: LONG_S };
})();
