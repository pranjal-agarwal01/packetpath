// Episode 04's picture: one ORIGIN server far away, EDGE servers in three cities, and YOU.
// Lines are drawn first and the shapes on top with filled faces, so lines plug into them.
var CD = (function () {
  var el = G.el;
  var ORIGIN = [780, 1070], EB = 1300, ES = 56, EDGES = [[330, 1275], [560, 1275], [790, 1275]];
  var CITY = ["MUMBAI", "LONDON", "TOKYO"], PHONE = [200, 1390];

  function seg(parent, a, b, cls) {
    return el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: cls || "ln-dim" }, parent);
  }
  function box(parent, ox, oy, s, cls) {
    var g = el("g", cls ? { class: cls } : {}, parent);
    G.wire(g, G.box(G.iso({ ox: ox, oy: oy, k: 1 }), [-s / 2, 0, -s / 2], [s, s, s]), { fill: true });
    return g;
  }
  function origin(parent) {
    var g = el("g", {}, parent);
    box(g, 780, 1110, 90);
    el("text", { x: 780, y: 1180, class: "lab-fg mid" }, g).textContent = "ORIGIN";
    el("text", { x: 780, y: 1210, class: "lab mid" }, g).textContent = "far away";
    return g;
  }
  function edge(parent, k) {
    var g = el("g", {}, parent), x = EDGES[k][0];
    box(g, x, EB, ES);
    el("text", { x: x, y: 1356, class: "lab-fg mid" }, g).textContent = "EDGE";
    el("text", { x: x, y: 1386, class: "lab mid" }, g).textContent = CITY[k];
    return g;
  }
  function phone(parent, x, y, w, h, label) {
    var g = el("g", {}, parent);
    el("rect", { x: x - w / 2, y: y - h / 2, width: w, height: h, rx: 12, class: "card-fg" }, g);
    var p = el("path", { d: "M" + (x - 9) + " " + (y - 14) + "L" + (x + 13) + " " + y + "L" + (x - 9) + " " + (y + 14) + "Z", class: "play" }, g);
    if (label) el("text", { x: x, y: y + h / 2 + 36, class: "lab-fg mid" }, g).textContent = label;
    g.play = p;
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
    tl.fromTo(p, { x: from[0], y: from[1], opacity: 0 }, { opacity: 1, duration: 0.08, immediateRender: false }, at);
    legs.forEach(function (leg) {
      tl.fromTo(p, { x: from[0], y: from[1] }, { x: leg[0][0], y: leg[0][1], duration: leg[1], ease: "power1.inOut", immediateRender: false }, at);
      at += leg[1]; from = leg[0];
    });
    tl.fromTo(p, { opacity: 1 }, { opacity: 0, duration: 0.1, immediateRender: false }, at - 0.05);
    return at;
  }
  // the stored copy sitting on an edge
  function item(parent, k) {
    var g = el("g", { opacity: 0 }, parent);
    G.solid(g, G.box(G.iso({ ox: EDGES[k][0], oy: EB, k: 1 }), [-11, ES, -11], [22, 22, 22]));
    return g;
  }
  function cross(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", { opacity: 0 }, g);
    el("circle", { r: 16, class: "x-c" }, i);
    el("path", { d: "M-6 -6L6 6M6 -6L-6 6", class: "x-m" }, i);
    return i;
  }
  function pulse(tl, node, t) {
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: 1.25, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: 1.25, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  return { seg: seg, box: box, origin: origin, edge: edge, phone: phone, packet: packet, travel: travel, item: item,
    cross: cross, pulse: pulse, ORIGIN: ORIGIN, EDGES: EDGES, PHONE: PHONE };
})();
