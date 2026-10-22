// Episode 12's pictures (simplified, from public descriptions of UPI): your phone, the banks that hold the
// money, and NPCI's switch in the middle. The app only carries messages; the banks move the money.
var UP = (function () {
  var el = G.el;

  function txt(parent, x, y, s, cls, o) {
    o = o || {};
    var t = el("text", { x: x, y: y, class: cls + (o.mid ? " mid" : "") }, parent);
    if (o.size) t.setAttribute("style", "font-size:" + o.size + "px");
    t.textContent = s;
    return t;
  }
  function card(parent, cx, cy, w, h, s, o) {
    o = o || {};
    var g = el("g", {}, parent), size = o.size || 28;
    el("rect", { x: cx - w / 2, y: cy - h / 2, width: w, height: h, rx: o.rx || 12, class: o.cls || "card-fg" }, g);
    g.t = txt(g, cx + (o.dx || 0), cy + size * 0.36, s, o.tcls || "mono-fg", { size: size, mid: true });
    return g;
  }
  function seg(parent, a, b, cls) {
    return el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: cls || "ln-dim" }, parent);
  }
  // a bank: a classical building; (cx, by) is the middle of its base
  function bank(parent, cx, by, label, coin) {
    var g = el("g", {}, parent);
    el("path", { d: "M" + (cx - 66) + " " + (by - 74) + "L" + cx + " " + (by - 116) + "L" + (cx + 66) + " " + (by - 74) + "Z", class: "bank" }, g);
    el("rect", { x: cx - 60, y: by - 70, width: 120, height: 10, class: "bank" }, g);
    [-38, -13, 13, 38].forEach(function (d) {
      el("path", { d: "M" + (cx + d) + " " + (by - 56) + "V" + (by - 12), class: "bank-c" }, g);
    });
    el("rect", { x: cx - 70, y: by - 10, width: 140, height: 12, class: "bank" }, g);
    if (coin) el("circle", { cx: cx, cy: by - 88, r: 9, class: "fg" }, g);
    if (label) txt(g, cx, by + 44, label, "lab-fg", { mid: true });
    return g;
  }
  // NPCI's switch: a hexagon with its name
  function hub(parent, cx, cy) {
    var g = el("g", {}, parent), r = 74, d = "";
    for (var k = 0; k < 6; k++) {
      var a = Math.PI / 6 + k * Math.PI / 3;
      d += (k ? "L" : "M") + (cx + r * Math.cos(a)).toFixed(1) + " " + (cy + r * Math.sin(a)).toFixed(1);
    }
    el("path", { d: d + "Z", class: "card-fg" }, g);
    txt(g, cx, cy + 11, "NPCI", "mono-fg", { size: 32, mid: true });
    return g;
  }
  // a phone with the UPI app open
  function phone(parent, cx, cy, label) {
    var g = el("g", {}, parent), w = 128, h = 210;
    el("rect", { x: cx - w / 2, y: cy - h / 2, width: w, height: h, rx: 20, class: "card-fg" }, g);
    el("path", { d: "M" + (cx - 16) + " " + (cy - h / 2 + 16) + "H" + (cx + 16), class: "ln" }, g);
    txt(g, cx, cy - 18, "UPI", "mono-fg", { size: 28, mid: true });
    el("rect", { x: cx - 38, y: cy + 22, width: 76, height: 34, rx: 7, class: "pill" }, g);
    txt(g, cx, cy + 47, "PAY", "pill-t", { size: 22, mid: true });
    if (label) txt(g, cx, cy + h / 2 + 40, label, "lab-fg", { mid: true });
    return g;
  }
  // a padlocked PIN chip
  function pin(parent, cx, cy) {
    var g = el("g", {}, parent);
    el("rect", { x: cx - 112, y: cy - 30, width: 224, height: 60, rx: 10, class: "card-fg" }, g);
    el("rect", { x: cx - 94, y: cy - 8, width: 28, height: 22, rx: 4, class: "fg" }, g);
    el("path", { d: "M" + (cx - 88) + " " + (cy - 8) + "V" + (cy - 15) + "A8 8 0 0 1 " + (cx - 72) + " " + (cy - 15) + "V" + (cy - 8), class: "ln-fg" }, g);
    txt(g, cx + 22, cy + 10, "PIN ••••", "mono-fg", { size: 28, mid: true });
    return g;
  }
  // a tick in a white disc (drawn, not a glyph)
  function tick(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", {}, g);
    el("circle", { r: 18, class: "chk-c" }, i);
    el("path", { d: "M-8 0.5L-2.5 6L8.5 -5.5", class: "chk-m" }, i);
    return i;
  }
  function packet(parent) {
    var g = el("g", { opacity: 0 }, parent);
    G.solid(g, G.box(G.iso({ ox: 0, oy: 10, k: 1 }), [-10, 0, -10], [20, 20, 20]));
    return g;
  }
  function travel(tl, parent, start, legs, t, node) {
    var p = node || packet(parent), at = t, from = start;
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
  function popTick(tl, node, t) {
    tl.fromTo(node, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }, t);
  }
  return { txt: txt, card: card, seg: seg, bank: bank, hub: hub, phone: phone, pin: pin, tick: tick, packet: packet,
    travel: travel, pop: pop, pulse: pulse, popTick: popTick };
})();
