// Episode 18's picture (simplified, from Netflix's public Open Connect material): your TV, Netflix's
// control servers drawn as a cloud (they run on AWS), and Open Connect boxes inside your internet provider.
var NF = (function () {
  var el = G.el;

  function seg(parent, a, b, cls) {
    return el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: cls || "ln" }, parent);
  }
  function tv(parent, x, y, label) {
    var g = el("g", {}, parent);
    el("rect", { x: x - 110, y: y - 70, width: 220, height: 140, rx: 12, class: "card-fg" }, g);
    el("path", { d: "M" + x + " " + (y + 70) + "V" + (y + 88) + "M" + (x - 44) + " " + (y + 90) + "H" + (x + 44), class: "ln-fg" }, g);
    var p = el("path", { d: "M" + (x - 16) + " " + (y - 24) + "L" + (x + 24) + " " + y + "L" + (x - 16) + " " + (y + 24) + "Z", class: "play" }, g);
    if (label) el("text", { x: x, y: y + 128, class: "lab-fg mid" }, g).textContent = label;
    g.play = p;
    return g;
  }
  // a cloud outline: flat base, three bumps (all arcs drawn counter-clockwise on screen)
  function cloud(parent, cx, cy, cls, label) {
    var g = el("g", {}, parent);
    var d = "M" + (cx - 95) + " " + (cy + 35) + "H" + (cx + 95) +
      "A40 40 0 0 0 " + (cx + 62) + " " + (cy - 18) +
      "A54 54 0 0 0 " + (cx - 30) + " " + (cy - 36) +
      "A46 46 0 0 0 " + (cx - 95) + " " + (cy + 35) + "Z";
    el("path", { d: d, class: cls || "cloud" }, g);
    if (label) el("text", { x: cx, y: cy + 78, class: "lab mid" }, g).textContent = label;
    return g;
  }
  // an Open Connect box: a wireframe cube, with a bright copy for "this one"
  function box(parent, x, y, s, label) {
    var g = el("g", {}, parent), B = G.box(G.iso({ ox: x, oy: y, k: 1 }), [-s / 2, 0, -s / 2], [s, s, s]);
    G.wire(el("g", {}, g), B, { fill: true });
    var hi = el("g", { class: "hi", opacity: 0 }, g);
    G.wire(hi, B, { fill: true });
    if (label) el("text", { x: x, y: y + s * 0.55 + 34, class: "lab-fg mid" }, g).textContent = label;
    g.hi = hi;
    return g;
  }
  function building(parent, x0, y0, x1, y1, label) {
    var g = el("g", {}, parent);
    el("rect", { x: x0, y: y0, width: x1 - x0, height: y1 - y0, rx: 14, class: "card" }, g);
    el("text", { x: (x0 + x1) / 2, y: y0 + 50, class: "lab mid" }, g).textContent = label;
    return g;
  }
  function film(parent) {
    var g = el("g", { opacity: 0 }, parent);
    el("rect", { x: -23, y: -17, width: 46, height: 34, rx: 4, class: "film" }, g);
    el("path", { d: "M-17 -11H17M-17 11H17", class: "film-h" }, g);
    return g;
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
  // a steady stream of K packets from a to b, moving from t0 to the end of the panel
  function stream(tl, parent, a, b, K, t0, dur, rate, visibleAtStart) {
    var g = el("g", visibleAtStart ? {} : { opacity: 0 }, parent), ps = [];
    for (var i = 0; i < K; i++) { var p = packet(g); p.setAttribute("opacity", 1); ps.push(p); }
    var S = { p: 0 };
    function draw() {
      for (var i = 0; i < K; i++) {
        var f = ((i / K) + S.p) % 1, x = a[0] + f * (b[0] - a[0]), y = a[1] + f * (b[1] - a[1]);
        ps[i].setAttribute("transform", "translate(" + x.toFixed(1) + " " + (y - 10).toFixed(1) + ")");
        ps[i].setAttribute("opacity", Math.min(1, f * 8, (1 - f) * 8).toFixed(2));
      }
    }
    draw();
    if (!visibleAtStart) tl.fromTo(g, { opacity: 0 }, { opacity: 1, duration: 0.3 }, t0);
    tl.fromTo(S, { p: 0 }, { p: dur * rate, duration: dur, ease: "none", onUpdate: draw, immediateRender: false }, t0);
    return g;
  }
  function cross(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", {}, g);
    el("circle", { r: 18, class: "x-c" }, i);
    el("path", { d: "M-7 -7L7 7M7 -7L-7 7", class: "x-m" }, i);
    return i;
  }
  function punch(tl, node, t, s) {
    s = s || 1.1;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, t);
  }
  return { seg: seg, tv: tv, cloud: cloud, box: box, building: building, film: film, packet: packet, travel: travel,
    stream: stream, cross: cross, punch: punch, pop: pop };
})();
