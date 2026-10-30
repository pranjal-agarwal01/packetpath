// Episode 26's picture (Meta's 4 Oct 2021 outage, simplified): three data centers as wireframe cubes joined
// by the BACKBONE, an audit tool that should have stopped the command, the DNS servers that announce routes
// to THE INTERNET, a phone that can't look facebook.com up, and an engineer who has to go on site.
var MO = (function () {
  var el = G.el;
  var TRI = [[290, 1455], [790, 1455], [540, 1325]], TS = 70;
  var LINKS = [[0, 2], [2, 1], [0, 1]];

  function seg(parent, a, b, cls) {
    return el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: cls || "ln" }, parent);
  }
  // a data center (or server): wireframe cube with filled faces; g.hi is a bright copy, g.lab its label
  function dc(parent, x, y, s, label, cls) {
    var g = el("g", {}, parent), B = G.box(G.iso({ ox: x, oy: y, k: 1 }), [-s / 2, 0, -s / 2], [s, s, s]);
    G.wire(el("g", {}, g), B, { fill: true });
    var hi = el("g", { class: "hi", opacity: 0 }, g);
    G.wire(hi, B, { fill: true });
    if (label) { g.lab = el("text", { x: x, y: y + s * 0.33 + 44, class: cls || "lab-fg mid" }, g); g.lab.textContent = label; }
    g.hi = hi;
    return g;
  }
  function centre(p) { return [p[0], p[1] - Math.round(TS * 0.44)]; }
  // the backbone: three data centers in a triangle, every pair linked. Lines first, cubes on top.
  // Each link has .base (grey), .on (bright copy) and .dead (dashed, broken in the middle).
  function backbone(parent, lit) {
    var g = el("g", {}, parent), lines = el("g", {}, g), top = el("g", {}, g);
    var links = LINKS.map(function (p) {
      var a = centre(TRI[p[0]]), b = centre(TRI[p[1]]), l = el("g", {}, lines);
      l.base = seg(l, a, b, "ln");
      l.on = seg(l, a, b, "ln-fg");
      l.on.setAttribute("opacity", lit ? 1 : 0);
      var dx = b[0] - a[0], dy = b[1] - a[1], n = Math.sqrt(dx * dx + dy * dy), q = 24 / n;
      var m0 = [a[0] + dx * (0.5 - q), a[1] + dy * (0.5 - q)], m1 = [a[0] + dx * (0.5 + q), a[1] + dy * (0.5 + q)];
      l.dead = el("path", { d: "M" + a[0] + " " + a[1] + "L" + m0[0].toFixed(1) + " " + m0[1].toFixed(1) + "M" + m1[0].toFixed(1) + " " + m1[1].toFixed(1) + "L" + b[0] + " " + b[1], class: "cut-l", opacity: 0 }, l);
      return l;
    });
    var cubes = TRI.map(function (p) { return dc(top, p[0], p[1], TS); });
    var lab = el("text", { x: 540, y: 1396, class: lit ? "lab-fg mid" : "lab mid" }, g);
    lab.textContent = "BACKBONE";
    return { g: g, links: links, cubes: cubes, lab: lab };
  }
  // an app tile, drawn offline: dashed card, the app's name as plain text, and an OFFLINE status row
  function tile(parent, cx, cy, name) {
    var g = el("g", {}, parent), w = 240, h = 150;
    el("rect", { x: cx - w / 2, y: cy - h / 2, width: w, height: h, rx: 16, class: "tile" }, g);
    el("text", { x: cx, y: cy - 10, class: "tile-t" }, g).textContent = name;
    el("circle", { cx: cx - 63, cy: cy + 27, r: 6, class: "off-d" }, g);
    el("text", { x: cx - 44, y: cy + 35, class: "off-t" }, g).textContent = "OFFLINE";
    return g;
  }
  // a terminal window: title bar with three dots and a small note, then one command line
  function term(parent, x0, y0, w, h, cmd, note) {
    var g = el("g", {}, parent);
    el("rect", { x: x0, y: y0, width: w, height: h, rx: 14, class: "card-fg" }, g);
    el("path", { d: "M" + x0 + " " + (y0 + 34) + "H" + (x0 + w), class: "ln" }, g);
    [0, 1, 2].forEach(function (k) { el("circle", { cx: x0 + 24 + k * 20, cy: y0 + 17, r: 5, class: "dotf" }, g); });
    if (note) el("text", { x: x0 + w - 22, y: y0 + 25, class: "note end" }, g).textContent = note;
    el("text", { x: x0 + 30, y: y0 + h - 26, class: "cmd-p" }, g).textContent = ">";
    el("text", { x: x0 + 76, y: y0 + h - 26, class: "cmd" }, g).textContent = cmd;
    return g;
  }
  // a shield with a check mark (the audit tool); g.tick and g.crack switch it to broken
  function shield(parent, x, y) {
    var g = el("g", {}, parent);
    el("path", { d: "M" + x + " " + (y - 54) + "L" + (x + 44) + " " + (y - 38) + "V" + (y + 2) + "Q" + (x + 44) + " " + (y + 40) + " " + x + " " + (y + 56) + "Q" + (x - 44) + " " + (y + 40) + " " + (x - 44) + " " + (y + 2) + "V" + (y - 38) + "Z", class: "shield" }, g);
    g.tick = el("path", { d: "M" + (x - 17) + " " + (y + 1) + "L" + (x - 5) + " " + (y + 14) + "L" + (x + 19) + " " + (y - 13), class: "shield-m" }, g);
    g.crack = el("path", { d: "M" + (x + 5) + " " + (y - 50) + "L" + (x - 9) + " " + (y - 22) + "L" + (x + 9) + " " + (y + 2) + "L" + (x - 7) + " " + (y + 28) + "L" + (x + 3) + " " + (y + 52), class: "crack" }, g);
    return g;
  }
  // a cloud outline: flat base, three bumps
  function cloud(parent, cx, cy, cls) {
    var d = "M" + (cx - 95) + " " + (cy + 35) + "H" + (cx + 95) +
      "A40 40 0 0 0 " + (cx + 62) + " " + (cy - 18) +
      "A54 54 0 0 0 " + (cx - 30) + " " + (cy - 36) +
      "A46 46 0 0 0 " + (cx - 95) + " " + (cy + 35) + "Z";
    return el("path", { d: d, class: cls || "cloud" }, parent);
  }
  function phone(parent, x, y) {
    var g = el("g", {}, parent);
    el("rect", { x: x - 48, y: y - 78, width: 96, height: 156, rx: 16, class: "card-fg" }, g);
    el("path", { d: "M" + (x - 16) + " " + (y + 60) + "H" + (x + 16), class: "ln" }, g);
    return g;
  }
  // a speech bubble sized for Geist Mono with its letter-spacing, tail at the lower left
  function bubble(parent, x, y, text, size) {
    size = size || 30;
    var w = text.length * size * 0.64 + 44, h = size + 30, g = el("g", {}, parent);
    el("path", { d: "M" + (x + 26) + " " + (y + h / 2 - 2) + "l8 18l10 -18z", class: "pill" }, g);
    el("rect", { x: x, y: y - h / 2, width: w, height: h, rx: h / 2, class: "pill" }, g);
    var t = el("text", { x: x + 22, y: y + size * 0.36, class: "pill-t" }, g);
    t.setAttribute("style", "font-size:" + size + "px");
    t.textContent = text;
    return g;
  }
  // a rack of three servers, status lights on (they kept running)
  function rack(parent, x0, y0) {
    var g = el("g", {}, parent);
    for (var k = 0; k < 3; k++) {
      var y = y0 + k * 70;
      el("rect", { x: x0, y: y, width: 220, height: 56, rx: 8, class: "card" }, g);
      el("circle", { cx: x0 + 30, cy: y + 28, r: 8, class: "led" }, g);
      el("path", { d: "M" + (x0 + 150) + " " + (y + 21) + "H" + (x0 + 194) + "M" + (x0 + 150) + " " + (y + 35) + "H" + (x0 + 194), class: "ln-dim" }, g);
    }
    return g;
  }
  function laptop(parent, x, y) {
    var g = el("g", {}, parent);
    el("rect", { x: x - 75, y: y - 52, width: 150, height: 96, rx: 8, class: "card-fg" }, g);
    el("path", { d: "M" + (x - 98) + " " + (y + 56) + "H" + (x + 98) + "L" + (x + 84) + " " + (y + 44) + "H" + (x - 84) + "Z", class: "card-fg" }, g);
    return g;
  }
  // a person: head and shoulders, standing on (x, y + 58)
  function person(parent, x, y) {
    var g = el("g", {}, parent);
    el("circle", { cx: x, cy: y - 46, r: 24, class: "usr-h" }, g);
    el("path", { d: "M" + (x - 46) + " " + (y + 58) + "V" + (y + 34) + "Q" + (x - 46) + " " + (y - 8) + " " + x + " " + (y - 8) + "Q" + (x + 46) + " " + (y - 8) + " " + (x + 46) + " " + (y + 34) + "V" + (y + 58), class: "usr-b" }, g);
    return g;
  }
  function cross(parent, x, y, r) {
    r = r || 18;
    var a = Math.round(r * 0.4), g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", {}, g);
    el("circle", { r: r, class: "x-c" }, i);
    el("path", { d: "M" + (-a) + " " + (-a) + "L" + a + " " + a + "M" + a + " " + (-a) + "L" + (-a) + " " + a, class: "x-m" }, i);
    return i;
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, t);
  }
  function popIn(tl, node, t) {
    tl.fromTo(node, { opacity: 0, scale: 0.4, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, t);
  }
  function fade(tl, node, t, a, b, d) {
    tl.fromTo(node, { opacity: a }, { opacity: b, duration: d || 0.3, ease: "power2.out", immediateRender: false }, t);
  }
  function punch(tl, node, t, s) {
    s = s || 1.08;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  return { el: el, seg: seg, dc: dc, backbone: backbone, tile: tile, term: term, shield: shield, cloud: cloud,
    phone: phone, bubble: bubble, rack: rack, laptop: laptop, person: person, cross: cross,
    pop: pop, popIn: popIn, fade: fade, punch: punch };
})();
