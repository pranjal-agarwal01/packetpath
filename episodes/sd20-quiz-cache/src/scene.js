// Episode 20's picture (a quiz): your BROWSER, the nearest CDN EDGE and the ORIGIN server in a row.
// A request travels left to right only as far as it must; the first copy it finds answers.
var QC = (function () {
  var el = G.el, Y = 1300, BX = 220, EX = 540, OX = 860;

  function seg(parent, a, b, cls) {
    return el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: cls || "ln" }, parent);
  }
  // a browser window: card, top bar, three dots
  function browser(parent, x, y, label, w, h) {
    w = w || 200; h = h || 140;
    var g = el("g", {}, parent);
    el("rect", { x: x - w / 2, y: y - h / 2, width: w, height: h, rx: 12, class: "card-fg" }, g);
    el("path", { d: "M" + (x - w / 2) + " " + (y - h / 2 + 34) + "H" + (x + w / 2), class: "ln" }, g);
    [0, 1, 2].forEach(function (k) {
      el("circle", { cx: x - w / 2 + 22 + k * 20, cy: y - h / 2 + 17, r: 5, class: "dotf" }, g);
    });
    if (label) el("text", { x: x, y: y + h / 2 + 44, class: "lab-fg mid" }, g).textContent = label;
    return g;
  }
  // a server as a wireframe cube; g.hi brightens it
  function server(parent, x, y, s, label) {
    var g = el("g", {}, parent), B = G.box(G.iso({ ox: x, oy: y + s * 0.45, k: 1 }), [-s / 2, 0, -s / 2], [s, s, s]);
    G.wire(el("g", {}, g), B, { fill: true });
    var hi = el("g", { class: "hi", opacity: 0 }, g);
    G.wire(hi, B, { fill: true });
    if (label) el("text", { x: x, y: y + s * 0.45 + 44 + s * 0.2, class: "lab-fg mid" }, g).textContent = label;
    g.hi = hi;
    return g;
  }
  // the three in a row, with the links between them
  function row(parent, lines) {
    seg(lines, [BX + 100, Y], [EX - 62, Y], "ln-dim");
    seg(lines, [EX + 62, Y], [OX - 68, Y], "ln-dim");
    return {
      b: browser(parent, BX, Y, "BROWSER"),
      e: server(parent, EX, Y, 86, "CDN EDGE"),
      o: server(parent, OX, Y, 96, "ORIGIN")
    };
  }
  function qmark(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", {}, g);
    el("circle", { r: 26, class: "q-c" }, i);
    el("text", { x: 0, y: 11, class: "q-t" }, i).textContent = "?";
    return i;
  }
  function check(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", { opacity: 0 }, g);
    el("circle", { r: 20, class: "chk-c" }, i);
    el("path", { d: "M-8 0.5L-2.5 6.5L8.5 -6", class: "chk-m" }, i);
    return i;
  }
  // a stored copy: a small page with a folded corner
  function doc(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", { opacity: 0 }, g);
    el("path", { d: "M-17 -22H7L17 -12V22H-17Z", class: "doc" }, i);
    el("path", { d: "M-9 -4H9M-9 4H9M-9 12H5", class: "doc-l" }, i);
    return i;
  }
  function packet(parent) {
    var g = el("g", { opacity: 0 }, parent);
    G.solid(g, G.box(G.iso({ ox: 0, oy: 10, k: 1 }), [-10, 0, -10], [20, 20, 20]));
    return g;
  }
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
  function punch(tl, node, t, s) {
    s = s || 1.15;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  function popIn(tl, node, t) {
    tl.fromTo(node, { opacity: 0, scale: 0.4, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, t);
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, t);
  }
  return { Y: Y, BX: BX, EX: EX, OX: OX, seg: seg, browser: browser, server: server, row: row, qmark: qmark,
    check: check, doc: doc, packet: packet, travel: travel, punch: punch, popIn: popIn, pop: pop };
})();
