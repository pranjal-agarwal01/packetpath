// Episode 06's picture: a user (or bot) on the left, the API on the right, and between them the
// rate limiter, drawn as a bucket of tokens. Each request that passes takes one token.
var TB = (function () {
  var el = G.el;
  var USER = [180, 1250], API = [860, 1262], TOP = [540, 1108];
  var SLOTS = [[495, 1368], [540, 1368], [585, 1368], [518, 1322], [562, 1322]];

  function seg(parent, a, b, cls) {
    return el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: cls || "ln-dim" }, parent);
  }
  function box(parent, ox, oy, s, cls) {
    var g = el("g", cls ? { class: cls } : {}, parent);
    G.wire(g, G.box(G.iso({ ox: ox, oy: oy, k: 1 }), [-s / 2, 0, -s / 2], [s, s, s]), { fill: true });
    return g;
  }
  function user(parent, label) {
    var g = el("g", {}, parent);
    el("rect", { x: USER[0] - 60, y: USER[1] - 48, width: 120, height: 96, rx: 14, class: "card-fg" }, g);
    el("circle", { cx: USER[0], cy: USER[1] - 12, r: 14, class: "usr-h" }, g);
    el("path", { d: "M" + (USER[0] - 24) + " " + (USER[1] + 30) + "Q" + USER[0] + " " + (USER[1] + 2) + " " + (USER[0] + 24) + " " + (USER[1] + 30), class: "usr-b" }, g);
    el("text", { x: USER[0], y: USER[1] + 86, class: "lab-fg mid" }, g).textContent = label || "USER";
    return g;
  }
  function api(parent) {
    var g = el("g", {}, parent);
    var ok = box(g, API[0], 1300, 86), dead = box(g, API[0], 1300, 86, "dead");
    dead.setAttribute("opacity", 0);
    el("text", { x: API[0], y: 1376, class: "lab-fg mid" }, g).textContent = "API";
    g.ok = ok; g.dead = dead;
    return g;
  }
  function bucket(parent) {
    var g = el("g", {}, parent);
    el("path", { d: "M428 1150L456 1392Q457 1404 470 1404H610Q623 1404 624 1392L652 1150", class: "bkt" }, g);
    el("path", { d: "M420 1150H660", class: "bkt-rim" }, g);
    return g;
  }
  function token(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", {}, g);
    el("circle", { r: 21, class: "tok" }, i);
    el("circle", { r: 12, class: "tok-in" }, i);
    return i;
  }
  function tokens(parent, n) {
    return SLOTS.slice(0, n).map(function (s) { return token(parent, s[0], s[1]); });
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
  // a request that passes: user -> over the bucket -> API
  function pass(tl, parent, t) {
    return travel(tl, parent, [USER[0] + 64, USER[1]], [[TOP, 0.22], [[API[0] - 50, API[1]], 0.26]], t);
  }
  // a request that is turned away at the bucket
  function bounce(tl, parent, t) {
    return travel(tl, parent, [USER[0] + 64, USER[1]], [[TOP, 0.25], [[USER[0] + 64, USER[1]], 0.3]], t);
  }
  function spend(tl, tok, t) {
    tl.fromTo(tok, { opacity: 1, y: 0 }, { opacity: 0, y: -40, duration: 0.25, ease: "power2.in", immediateRender: false }, t);
  }
  function fill(tl, tok, t) {
    tl.fromTo(tok, { opacity: 0, y: -160 }, { opacity: 1, y: 0, duration: 0.45, ease: "bounce.out", immediateRender: false }, t);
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
  return { seg: seg, box: box, user: user, api: api, bucket: bucket, token: token, tokens: tokens, packet: packet,
    travel: travel, pass: pass, bounce: bounce, spend: spend, fill: fill, cross: cross, pop: pop,
    USER: USER, API: API, TOP: TOP, SLOTS: SLOTS };
})();
