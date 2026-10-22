// Episode 13 (quiz): five shuffled step cards and five numbered slots. Each step slides one card into its
// slot as its name is said; cards already placed stay dim in their slots, the rest wait dim where they lay.
var QZ = (function () {
  var el = G.el;
  var ORDER = ["DNS", "TCP", "TLS", "HTTP", "RENDER"];
  // where each card lies in the shuffled pile: x, y, rotation
  var PILE = { TLS: [262, 1068, -6], RENDER: [528, 1056, 4], DNS: [800, 1078, -4], HTTP: [392, 1182, 5], TCP: [668, 1190, -5] };
  var SY = 1388, SX = [204, 372, 540, 708, 876], CW = 150, CH = 80;

  function card(parent, name, cls) {
    var g = el("g", {}, parent);
    el("rect", { x: -CW / 2, y: -CH / 2, width: CW, height: CH, rx: 12, class: cls || "qc" }, g);
    var t = el("text", { x: 0, y: 11, class: "mono-fg mid" }, g);
    t.setAttribute("style", "font-size:30px");
    t.textContent = name;
    return g;
  }
  function at(g, x, y, r) {
    g.setAttribute("transform", "translate(" + x + " " + y + ")" + (r ? " rotate(" + r + ")" : ""));
    return g;
  }
  function slots(parent) {
    var g = el("g", {}, parent);
    SX.forEach(function (x, i) {
      el("rect", { x: x - CW / 2 - 6, y: SY - CH / 2 - 6, width: CW + 12, height: CH + 12, rx: 14, class: "slot" }, g);
      var n = el("text", { x: x, y: SY + CH / 2 + 46, class: "lab mid" }, g);
      n.textContent = String(i + 1);
    });
    return g;
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.38, ease: "power3.out" }, t);
  }
  function pulse(tl, node, t, s) {
    s = s || 1.1;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  // the hook: every card in the pile, bright, over the empty slots
  function pile(parent) {
    var g = el("g", {}, parent);
    ORDER.forEach(function (name) { var p = PILE[name]; at(card(g, name), p[0], p[1], p[2]); });
    return g;
  }
  // step k: cards before k placed (dim), card k slides from the pile into slot k on tMove, the rest wait dim
  function step(tl, svg, k, tMove) {
    var base = el("g", {}, svg), mov = el("g", {}, svg);
    slots(base);
    ORDER.forEach(function (name, i) {
      if (i < k) at(card(base, name, "qc-done"), SX[i], SY).setAttribute("opacity", 0.62);
      if (i > k) { var p = PILE[name]; at(card(base, name, "qc-wait"), p[0], p[1], p[2]).setAttribute("opacity", 0.46); }
    });
    var p = PILE[ORDER[k]], c = card(mov, ORDER[k]);
    tl.fromTo(c, { x: p[0], y: p[1], rotation: p[2], transformOrigin: "50% 50%" },
      { x: SX[k], y: SY, rotation: 0, duration: 0.75, ease: "power2.inOut" }, tMove);
    return c;
  }
  return { ORDER: ORDER, PILE: PILE, SX: SX, SY: SY, card: card, at: at, slots: slots, pile: pile, step: step,
    pop: pop, pulse: pulse };
})();
