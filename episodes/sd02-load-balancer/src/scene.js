// Episode 02's one picture, shared by every step panel so the eye learns it once:
// USERS -> app.com -> LOAD BALANCER -> a row of servers. Lines are drawn first and the boxes
// on top with filled faces, so a line looks plugged into the middle of a box.
var LBS = (function () {
  var el = G.el;
  var ROW_Y = 1010, LB_Y = 1215, SRV_Y = 1415, S = 72;
  var SX = [396, 540, 684], SX5 = [252, 396, 540, 684, 828];
  var PILL = [540, ROW_Y], HUB = [540, LB_Y - 16];

  function users(parent, x, y, cols, rows, label) {
    var g = el("g", {}, parent), dots = [];
    for (var i = 0; i < cols * rows; i++) {
      var c = i % cols, r = Math.floor(i / cols);
      dots.push(el("circle", { cx: x + (c - (cols - 1) / 2) * 26, cy: y + (r - (rows - 1) / 2) * 26, r: 7, class: "usr" }, g));
    }
    el("text", { x: x, y: y + rows * 12 + 44, class: "lab mid" }, g).textContent = label || "USERS";
    return { g: g, dots: dots };
  }

  function seg(parent, a, b, cls) {
    return el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: cls || "ln-dim" }, parent);
  }

  function box(parent, ox, oy, at, size, cls) {
    var g = el("g", cls ? { class: cls } : {}, parent);
    G.wire(g, G.box(G.iso({ ox: ox, oy: oy, k: 1 }), at, size), { fill: true });
    return g;
  }

  // a server: normal, highlighted and dead copies stacked, so states crossfade
  function server(parent, x) {
    var g = el("g", {}, parent);
    var at = [-S / 2, 0, -S / 2], size = [S, S, S];
    return { g: g, x: x, c: [x, SRV_Y - S * 0.44], base: box(g, x, SRV_Y, at, size),
      hi: box(g, x, SRV_Y, at, size, "hi"), dead: box(g, x, SRV_Y, at, size, "dead") };
  }

  function servers(parent, xs) {
    return xs.map(function (x) {
      var s = server(parent, x);
      s.hi.setAttribute("opacity", 0);
      s.dead.setAttribute("opacity", 0);
      return s;
    });
  }

  function balancer(parent) {
    var g = el("g", {}, parent);
    box(g, 540, LB_Y, [-110, 0, -45], [220, 36, 90]);
    var lab = el("text", { x: 120, y: LB_Y - 6, class: "lab-fg" }, g);
    lab.textContent = "LOAD BALANCER";
    return { g: g, lab: lab };
  }

  // the whole picture; opts.lb false leaves the balancer out, opts.xs picks the servers
  function scene(svg, opts) {
    opts = opts || {};
    var lines = el("g", {}, svg), top = el("g", {}, svg);
    var r = { lines: lines };
    r.users = users(top, 250, ROW_Y, 3, 3);
    r.uline = seg(lines, [300, ROW_Y], [470, ROW_Y], "ln");
    r.addr = G.pill(top, PILL[0], PILL[1], "app.com", { align: "mid", size: 30, outline: true });
    if (opts.lb !== false) {
      r.hubLine = seg(lines, PILL, HUB, "ln");
      r.lb = balancer(top);
    }
    r.srv = servers(top, opts.xs || SX);
    r.fan = r.srv.map(function (s) { return seg(lines, HUB, s.c, "ln-dim"); });
    r.lit = r.srv.map(function (s) { var l = seg(lines, HUB, s.c, "ln-fg"); l.setAttribute("opacity", 0); return l; });
    r.req = el("g", {}, svg);
    return r;
  }

  // a request: the small solid packet from Episode 01
  function packet(parent) {
    var g = el("g", { opacity: 0 }, parent);
    G.solid(g, G.box(G.iso({ ox: 0, oy: 10, k: 1 }), [-10, 0, -10], [20, 20, 20]));
    return g;
  }

  // send one request from app.com through the balancer to server s, arriving about t + 0.55
  function send(tl, r, s, t, hold) {
    var p = packet(r.req);
    tl.fromTo(p, { x: PILL[0], y: PILL[1], opacity: 0 }, { opacity: 1, duration: 0.08, immediateRender: false }, t);
    tl.fromTo(p, { x: PILL[0], y: PILL[1] }, { x: HUB[0], y: HUB[1], duration: 0.22, ease: "power1.in", immediateRender: false }, t);
    var go = t + 0.22 + (hold || 0);
    if (!s) return p;
    var k = r.srv.indexOf(s);
    tl.fromTo(p, { x: HUB[0], y: HUB[1] }, { x: s.c[0], y: s.c[1], duration: 0.32, ease: "power1.out", immediateRender: false }, go);
    tl.fromTo(p, { opacity: 1 }, { opacity: 0, duration: 0.1, immediateRender: false }, go + 0.3);
    if (k >= 0) {
      tl.fromTo(r.lit[k], { opacity: 0 }, { opacity: 1, duration: 0.1, immediateRender: false }, go);
      tl.fromTo(r.lit[k], { opacity: 1 }, { opacity: 0, duration: 0.3, immediateRender: false }, go + 0.45);
    }
    return p;
  }

  function check(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", { opacity: 0 }, g);
    el("circle", { r: 16, class: "chk-c" }, i);
    el("path", { d: "M-7 0.5L-2 5.5L7.5 -5", class: "chk-m" }, i);
    return i;
  }

  function cross(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", { opacity: 0 }, g);
    el("circle", { r: 16, class: "x-c" }, i);
    el("path", { d: "M-6 -6L6 6M6 -6L-6 6", class: "x-m" }, i);
    return i;
  }

  return { scene: scene, send: send, packet: packet, check: check, cross: cross, users: users, seg: seg,
    box: box, SX: SX, SX5: SX5, PILL: PILL, HUB: HUB, ROW_Y: ROW_Y, SRV_Y: SRV_Y, S: S };
})();
