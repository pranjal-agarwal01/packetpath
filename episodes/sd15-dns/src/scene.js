// Episode 15's picture: your LAPTOP asks a RESOLVER, and the resolver asks a column of three name
// servers in turn: ROOT, then .COM (the top-level domain), then Google's own (authoritative) servers.
// Lines are drawn first and the boxes on top with filled faces, so lines plug into them.
var DN = (function () {
  var el = G.el;
  var LAP = [190, 1280], RES = [440, 1310], COLX = 700, COLY = [1130, 1280, 1430];
  var NAMES = ["ROOT", ".COM", "GOOGLE NS"], SUBS = ["( . )", "TOP-LEVEL", "AUTHORITATIVE"], OUT = [485, 1268];

  function seg(parent, a, b, cls) {
    return el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: cls || "ln-dim" }, parent);
  }
  function box(parent, ox, oy, s, cls) {
    var g = el("g", cls ? { class: cls } : {}, parent);
    G.wire(g, G.box(G.iso({ ox: ox, oy: oy, k: 1 }), [-s / 2, 0, -s / 2], [s, s, s]), { fill: true });
    return g;
  }
  function laptop(parent, label) {
    var g = el("g", {}, parent), x = LAP[0], y = LAP[1];
    el("rect", { x: x - 65, y: y - 48, width: 130, height: 84, rx: 8, class: "card-fg" }, g);
    el("path", { d: "M" + (x - 86) + " " + (y + 48) + "H" + (x + 86) + "L" + (x + 74) + " " + (y + 36) + "H" + (x - 74) + "Z", class: "card-fg" }, g);
    if (label !== false) el("text", { x: x, y: y + 96, class: "lab-fg mid" }, g).textContent = "LAPTOP";
    return g;
  }
  function resolver(parent, sub) {
    var g = el("g", {}, parent);
    box(g, RES[0], RES[1], 80);
    el("text", { x: RES[0], y: RES[1] + 76, class: "lab-fg mid" }, g).textContent = "RESOLVER";
    if (sub) g.sub = el("text", { x: RES[0], y: RES[1] + 108, class: "lab mid" }, g);
    if (sub) g.sub.textContent = sub;
    return g;
  }
  // name server k of the column (0 root, 1 .com, 2 google), labelled to its right; g.sub is the second line
  function ns(parent, k, label) {
    var g = el("g", {}, parent);
    box(g, COLX, COLY[k], 62);
    if (label !== false) {
      el("text", { x: COLX + 56, y: COLY[k] - 30, class: "lab-fg" }, g).textContent = NAMES[k];
      g.sub = el("text", { x: COLX + 56, y: COLY[k] + 2, class: "sub-l" }, g);
      g.sub.textContent = SUBS[k];
    }
    return g;
  }
  // a speech bubble sized for Geist Mono with its letter-spacing (G.bubble runs a little tight)
  function bubble(parent, x, y, text, o) {
    o = o || {};
    var size = o.size || 30, w = text.length * size * 0.64 + 44, h = size + 30;
    var g = el("g", {}, parent);
    var tx = o.tail === "right" ? x + w - 34 : x + 26;
    el("path", { d: "M" + tx + " " + (y + h / 2 - 2) + "l8 18l10 -18z", class: "pill" }, g);
    el("rect", { x: x, y: y - h / 2, width: w, height: h, rx: h / 2, class: "pill" }, g);
    var t = el("text", { x: x + 22, y: y + size * 0.36, class: "pill-t" }, g);
    t.setAttribute("style", "font-size:" + size + "px");
    t.textContent = text;
    return g;
  }
  function inPt(k) { return [COLX - 40, COLY[k] - 22]; }
  function fan(parent, k, cls) { return seg(parent, OUT, inPt(k), cls || "ln"); }
  function lapLine(parent, cls) { return seg(parent, [LAP[0] + 70, LAP[1]], [RES[0] - 50, LAP[1]], cls || "ln"); }
  function packet(parent) {
    var g = el("g", { opacity: 0 }, parent);
    G.solid(g, G.box(G.iso({ ox: 0, oy: 10, k: 1 }), [-10, 0, -10], [20, 20, 20]));
    return g;
  }
  // move a packet along points: legs = [[point, seconds], ...]; returns the end time
  function travel(tl, parent, start, legs, t, node) {
    var p = node || packet(parent), at = t, from = start;
    tl.fromTo(p, { x: from[0], y: from[1], opacity: 0 }, { opacity: 1, duration: 0.08, immediateRender: false }, at);
    legs.forEach(function (leg) {
      tl.fromTo(p, { x: from[0], y: from[1] }, { x: leg[0][0], y: leg[0][1], duration: leg[1], ease: "power1.inOut", immediateRender: false }, at);
      at += leg[1]; from = leg[0];
    });
    tl.fromTo(p, { opacity: 1 }, { opacity: 0, duration: 0.1, immediateRender: false }, at - 0.05);
    return at;
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, t);
  }
  function show(tl, node, t) {
    tl.fromTo(node, { opacity: 0 }, { opacity: 1, duration: 0.35, ease: "power2.out" }, t);
  }
  function pulse(tl, node, t, s) {
    s = s || 1.1;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  return { seg: seg, box: box, bubble: bubble, laptop: laptop, resolver: resolver, ns: ns, fan: fan, lapLine: lapLine, inPt: inPt,
    packet: packet, travel: travel, pop: pop, show: show, pulse: pulse, LAP: LAP, RES: RES, OUT: OUT, COLX: COLX, COLY: COLY };
})();
