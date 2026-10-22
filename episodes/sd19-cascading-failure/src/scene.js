// Episode 19's picture: services as cards in a row (CALLER -> A -> B). A slow service is drawn dashed;
// requests that wait stack up above the card that holds them.
var CF = (function () {
  var el = G.el, Y = 1250, W = 170, H = 120;

  // a service card; g.ok / g.dead switch between solid and dashed (slow)
  function svc(parent, x, name, size) {
    var g = el("g", {}, parent);
    var ok = el("rect", { x: x - W / 2, y: Y - H / 2, width: W, height: H, rx: 14, class: "card-fg" }, g);
    var dead = el("rect", { x: x - W / 2, y: Y - H / 2, width: W, height: H, rx: 14, class: "svc-dead", opacity: 0 }, g);
    var t = el("text", { x: x, y: Y + (size || 46) * 0.36, class: "svc-t" }, g);
    if (size) t.setAttribute("style", "font-size:" + size + "px");
    t.textContent = name;
    g.ok = ok; g.dead = dead; g.t = t; g.x = x;
    return g;
  }
  function slowNow(s) { s.ok.setAttribute("opacity", 0); s.dead.setAttribute("opacity", 1); s.t.setAttribute("opacity", 0.6); }
  function goSlow(tl, s, t) {
    tl.fromTo(s.ok, { opacity: 1 }, { opacity: 0, duration: 0.35, immediateRender: false }, t);
    tl.fromTo(s.dead, { opacity: 0 }, { opacity: 1, duration: 0.35, immediateRender: false }, t);
    tl.fromTo(s.t, { opacity: 1 }, { opacity: 0.6, duration: 0.35, immediateRender: false }, t);
  }
  // a link from card a to card b, arrow head at b
  function link(parent, a, b, cls) {
    var g = el("g", {}, parent), x0 = a.x + W / 2 + 10, x1 = b.x - W / 2 - 12;
    el("path", { d: "M" + x0 + " " + Y + "H" + x1, class: cls || "ln" }, g);
    G.arrowHead(g, x1, Y, 0, cls || "ln");
    g.x0 = x0; g.x1 = x1;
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
  // waiting requests stacked above a card; returns the chips (bottom first)
  function pile(parent, x, n) {
    var out = [];
    for (var k = 0; k < n; k++) {
      var c = el("g", { opacity: 0 }, parent);
      el("rect", { x: x - 34, y: Y - H / 2 - 40 - k * 30, width: 68, height: 22, rx: 6, class: "chip" }, c);
      out.push(c);
    }
    return out;
  }
  function stack(tl, chips, t, gap) {
    chips.forEach(function (c, k) {
      tl.fromTo(c, { opacity: 0, y: -24 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out", immediateRender: false }, t + k * (gap || 0.16));
    });
  }
  function cross(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", { opacity: 0 }, g);
    el("circle", { r: 16, class: "x-c" }, i);
    el("path", { d: "M-6 -6L6 6M6 -6L-6 6", class: "x-m" }, i);
    return i;
  }
  function popX(tl, node, t) {
    tl.fromTo(node, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)", immediateRender: false }, t);
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, t);
  }
  return { Y: Y, W: W, H: H, svc: svc, slowNow: slowNow, goSlow: goSlow, link: link, packet: packet, travel: travel,
    pile: pile, stack: stack, cross: cross, popX: popX, pop: pop };
})();
