// Episode 10's picture (simplified): your phone, your friend's phone, and WhatsApp's server between them.
// The message always goes phone -> server -> phone, sealed; the ticks under your phone show how far it got.
var WA = (function () {
  var el = G.el;
  var YOU = [210, 1290], FRIEND = [870, 1290], SRV = [540, 1140], TICKY = 1478;

  function phone(parent, p, label, cls) {
    var g = el("g", cls ? { class: cls } : {}, parent);
    el("rect", { x: p[0] - 65, y: p[1] - 100, width: 130, height: 200, rx: 18, class: "ph" }, g);
    el("path", { d: "M" + (p[0] - 14) + " " + (p[1] - 86) + "H" + (p[0] + 14), class: "ph-l" }, g);
    if (label) {
      var t = el("text", { x: p[0], y: p[1] + 142, class: "lab-fg mid" }, g);
      t.textContent = label;
      if (cls) t.setAttribute("data-layout-allow-overlap", "");
    }
    return g;
  }
  // a chat bubble (two text lines) inside a phone
  function bubble(parent, x, y) {
    var g = el("g", {}, parent);
    el("rect", { x: x - 46, y: y - 28, width: 92, height: 56, rx: 12, class: "bub" }, g);
    el("path", { d: "M" + (x - 30) + " " + (y - 8) + "H" + (x + 28) + "M" + (x - 30) + " " + (y + 10) + "H" + (x + 14), class: "bub-l" }, g);
    return g;
  }
  // a sealed envelope with a padlock; s scales it
  function envelope(parent, s) {
    s = s || 1;
    var g = el("g", {}, parent), w = 64 * s, h = 44 * s;
    el("rect", { x: -w / 2, y: -h / 2, width: w, height: h, rx: 5 * s, class: "env" }, g);
    el("path", { d: "M" + (-w / 2) + " " + (-h / 2) + "L0 " + (h * 0.12) + "L" + (w / 2) + " " + (-h / 2), class: "env-f" }, g);
    var lk = el("g", { transform: "translate(" + (w * 0.34) + " " + (h * 0.3) + ")" }, g);
    el("path", { d: "M" + (-7 * s) + " " + (-4 * s) + "V" + (-10 * s) + "A" + (7 * s) + " " + (7 * s) + " 0 0 1 " + (7 * s) + " " + (-10 * s) + "V" + (-4 * s), class: "lk-s" }, lk);
    el("rect", { x: -10 * s, y: -5 * s, width: 20 * s, height: 16 * s, rx: 3 * s, class: "lk-b" }, lk);
    return g;
  }
  function server(parent) {
    var g = el("g", {}, parent);
    G.wire(g, G.box(G.iso({ ox: SRV[0], oy: SRV[1], k: 1 }), [-45, 0, -45], [90, 90, 90]), { fill: true });
    el("text", { x: SRV[0], y: SRV[1] + 52, class: "lab-fg mid" }, g).textContent = "SERVER";
    return g;
  }
  function routes(parent, cls) {
    var g = el("g", {}, parent);
    el("path", { d: "M" + (YOU[0] + 40) + " " + (YOU[1] - 100) + "L" + (SRV[0] - 70) + " " + (SRV[1] - 20), class: cls || "ln-dim" }, g);
    el("path", { d: "M" + (SRV[0] + 70) + " " + (SRV[1] - 20) + "L" + (FRIEND[0] - 40) + " " + (FRIEND[1] - 100), class: cls || "ln-dim" }, g);
    return g;
  }
  // ticks under your phone: n checks, grey or lit, with a status word
  function ticks(parent, n, word, lit) {
    var g = el("g", {}, parent), x = 150, y = TICKY;
    for (var i = 0; i < n; i++) {
      el("path", { d: "M" + (x + i * 16) + " " + (y - 4) + "l9 10l17 -21", class: lit ? "tk-on" : "tk" }, g);
    }
    el("text", { x: x + 40 + (n - 1) * 16 + 12, y: y + 9, class: "lab-fg" }, g).textContent = word;
    return g;
  }
  // move a node through points: legs = [[point, seconds], ...]
  function travel(tl, node, start, legs, t) {
    var at = t, from = start;
    tl.fromTo(node, { x: from[0], y: from[1], opacity: 0 }, { opacity: 1, duration: 0.1, immediateRender: false }, at);
    legs.forEach(function (leg) {
      tl.fromTo(node, { x: from[0], y: from[1] }, { x: leg[0][0], y: leg[0][1], duration: leg[1], ease: "power1.inOut", immediateRender: false }, at);
      at += leg[1]; from = leg[0];
    });
    return at;
  }
  function cross(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", { opacity: 0 }, g);
    el("circle", { r: 16, class: "x-c" }, i);
    el("path", { d: "M-6 -6L6 6M6 -6L-6 6", class: "x-m" }, i);
    return i;
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, t);
  }
  function show(tl, node, t, d) {
    tl.fromTo(node, { opacity: 0 }, { opacity: 1, duration: d || 0.25, immediateRender: false }, t);
  }
  function hide(tl, node, t, d) {
    tl.fromTo(node, { opacity: 1 }, { opacity: 0, duration: d || 0.25, immediateRender: false }, t);
  }
  return { phone: phone, bubble: bubble, envelope: envelope, server: server, routes: routes, ticks: ticks,
    travel: travel, cross: cross, pop: pop, show: show, hide: hide, YOU: YOU, FRIEND: FRIEND, SRV: SRV };
})();
