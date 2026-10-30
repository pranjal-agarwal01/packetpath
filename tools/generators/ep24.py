import ast
import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css

EP = "sd24-rate-limiter-shared"

SCENE = r'''// Episode 24's picture (rate limiter, part 2 of Episode 17): a CLIENT on the left, two SERVERS in the middle
// and, on the right, either one counter card per server (the problem) or one shared store holding the counter (the fix).
var RS = (function () {
  var el = G.el;
  var CLI = [180, 1250], SX = 470, SY = [1150, 1350], S = 64;
  var CX = 800, CW = 240, CH = 72;
  var ST = { t: 1127, b: 1347, rx: 140, ry: 26 }, STY = 1250;

  function seg(parent, a, b, cls) {
    return el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: cls || "ln" }, parent);
  }
  // a server: a wireframe cube whose visual centre is (x, yc)
  function cube(parent, x, yc) {
    var g = el("g", {}, parent);
    G.wire(g, G.box(G.iso({ ox: x, oy: yc + 0.44 * S, k: 1 }), [-S / 2, 0, -S / 2], [S, S, S]), { fill: true });
    return g;
  }
  function phone(parent) {
    var g = el("g", {}, parent), x = CLI[0], y = CLI[1];
    el("rect", { x: x - 48, y: y - 78, width: 96, height: 156, rx: 16, class: "card-fg" }, g);
    el("path", { d: "M" + (x - 16) + " " + (y + 60) + "H" + (x + 16), class: "ln" }, g);
    el("text", { x: x, y: y + 120, class: "lab-fg mid" }, g).textContent = "CLIENT";
    return g;
  }
  function cliOut() { return [CLI[0] + 54, CLI[1]]; }
  // where a request leaves the phone (a little clear of its edge, on the wire)
  function cliGo(k) { return [CLI[0] + 68, CLI[1] + (k ? 7 : -7)]; }
  function srvIn(k) { return [SX - 46, SY[k] + 4]; }
  // a counter card: one text per value, stacked, only the first shown (tick() swaps them)
  function card(parent, x, y, texts) {
    var g = el("g", {}, parent);
    el("rect", { x: x - CW / 2, y: y - CH / 2, width: CW, height: CH, rx: 12, class: "card-fg" }, g);
    g.t = texts.map(function (s, i) {
      var t = el("text", { x: x, y: y + 12, class: "cnt", opacity: i ? 0 : 1, "data-layout-allow-overlap": "" }, g);
      t.textContent = s;
      return t;
    });
    return g;
  }
  // the shared store: a cylinder; cls "st" alive, "st-dead" dashed
  function cyl(parent, cls) {
    var g = el("g", {}, parent), x = CX, t = ST.t, b = ST.b, rx = ST.rx, ry = ST.ry;
    el("path", { d: "M" + (x - rx) + " " + t + "V" + b + "A" + rx + " " + ry + " 0 0 0 " + (x + rx) + " " + b + "V" + t, class: cls }, g);
    el("ellipse", { cx: x, cy: t, rx: rx, ry: ry, class: cls }, g);
    return g;
  }
  function store(parent, label, dead) {
    var g = el("g", {}, parent);
    g.ok = cyl(g, "st");
    if (dead) { g.dead = cyl(g, "st-dead"); g.dead.setAttribute("opacity", 0); }
    g.label = el("text", { x: CX, y: ST.b + ST.ry + 47, class: "lab-fg mid" }, g);
    g.label.textContent = label;
    return g;
  }
  // a key and its count, inside the store (values stacked like card())
  function kv(parent, key, vals) {
    var g = el("g", {}, parent), y = STY - 7, w = 236, h = 112;
    el("rect", { x: CX - w / 2, y: y - h / 2, width: w, height: h, rx: 12, class: "card-fg" }, g);
    g.key = el("text", { x: CX, y: y - 18, class: "kv-k" }, g);
    g.key.textContent = key;
    el("path", { d: "M" + (CX - 96) + " " + (y - 2) + "H" + (CX + 96), class: "ln-dim" }, g);
    g.t = vals.map(function (s, i) {
      var t = el("text", { x: CX, y: y + 42, class: "kv-v", opacity: i ? 0 : 1, "data-layout-allow-overlap": "" }, g);
      t.textContent = s;
      return t;
    });
    return g;
  }
  function note(parent, x, y, anchor) {
    var t = el("text", { x: x, y: y, class: "exn " + (anchor || "") }, parent);
    t.textContent = "(EXAMPLE)";
    return t;
  }
  // client, wires and the two servers; mode "cards" adds a counter card per server, "store" wires both servers
  // to the shared store's place on the right
  function net(top, lines, mode, texts) {
    var n = { cw: el("g", {}, lines), sw: el("g", {}, lines) };
    [0, 1].forEach(function (k) { seg(n.cw, cliOut(), srvIn(k)); });
    n.cli = phone(top);
    n.srv = [0, 1].map(function (k) { return cube(top, SX, SY[k]); });
    if (mode === "cards") n.cards = [0, 1].map(function (k) {
      seg(n.sw, [SX + 50, SY[k]], [CX - CW / 2, SY[k]]);
      return card(top, CX, SY[k], texts);
    });
    if (mode === "store") [0, 1].forEach(function (k) { seg(n.sw, [SX + 50, SY[k]], [CX - CW / 2, STY]); });
    return n;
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
  // a "+1" riding the wire from server k into the store; returns its arrival time
  function plus(tl, parent, k, t, d) {
    var A = [SX + 50, SY[k]], B = [CX - CW / 2, STY];
    function p(s) { return [A[0] + s * (B[0] - A[0]), A[1] + s * (B[1] - A[1])]; }
    var a = p(0.2), b = p(0.76);
    var g = el("g", { opacity: 0 }, parent);
    G.pill(g, 0, 0, "+1", { align: "mid", size: 24, h: 36 });
    tl.fromTo(g, { x: a[0], y: a[1], opacity: 0 }, { opacity: 1, duration: 0.08, immediateRender: false }, t);
    tl.fromTo(g, { x: a[0], y: a[1] }, { x: b[0], y: b[1], duration: d, ease: "power1.inOut", immediateRender: false }, t);
    tl.fromTo(g, { opacity: 1 }, { opacity: 0, duration: 0.12, immediateRender: false }, t + d - 0.08);
    return t + d;
  }
  function cross(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", { opacity: 0 }, g);
    el("circle", { r: 18, class: "x-c" }, i);
    el("path", { d: "M-7 -7L7 7M7 -7L-7 7", class: "x-m" }, i);
    return i;
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, t);
  }
  function pulse(tl, node, t, s) {
    s = s || 1.1;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  // a counter's value i -> i + 1 at t (with a small pulse unless quiet)
  function tick(tl, c, i, t, quiet) {
    tl.fromTo(c.t[i], { opacity: 1 }, { opacity: 0, duration: 0.12, immediateRender: false }, t);
    tl.fromTo(c.t[i + 1], { opacity: 0 }, { opacity: 1, duration: 0.12, immediateRender: false }, t);
    if (!quiet) pulse(tl, c, t, 1.06);
  }
  function die(tl, s, t) {
    tl.fromTo(s.ok, { opacity: 1 }, { opacity: 0, duration: 0.35, immediateRender: false }, t);
    tl.fromTo(s.dead, { opacity: 0 }, { opacity: 1, duration: 0.35, immediateRender: false }, t);
    tl.fromTo(s.label, { opacity: 1 }, { opacity: 0.45, duration: 0.35, immediateRender: false }, t);
  }
  return { seg: seg, cube: cube, phone: phone, cliOut: cliOut, cliGo: cliGo, srvIn: srvIn, card: card, store: store, kv: kv, note: note,
    net: net, travel: travel, plus: plus, cross: cross, pop: pop, pulse: pulse, tick: tick, die: die,
    CLI: CLI, SX: SX, SY: SY, CX: CX, CW: CW, ST: ST, STY: STY };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): one client, two servers, each with its own LIMIT 100 counter: twice the limit.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg);
          var n = RS.net(top, lines, "cards", ["LIMIT 100"]);
          RS.note(svg, RS.CX + RS.CW / 2, 1418, "end");
          G.pill(svg, 540, 1040, "RATE LIMITER · PART 2", { align: "mid", size: 24, h: 40, outline: true });
          var dbl = G.pill(svg, 540, 1478, "2 SERVERS = 2× THE LIMIT", { align: "mid", size: 30, h: 54 });
          RS.pulse(tl, n.srv, C.two - 0.05, 1.12);
          RS.pulse(tl, dbl, C.double - 0.05, 1.08);
          RS.pulse(tl, n.cards, Math.min(C.counter - 0.1, C.out - 0.8), 1.08);
''')
FR["02-local"] = dict(note="Each server keeps its own count and only sees the requests that land on it.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var n = RS.net(top, lines, "cards", ["0 / 100", "1 / 100", "2 / 100", "3 / 100"]);
          RS.note(svg, RS.CX + RS.CW / 2, 1418, "end");
          // requests land on one server, then the other; each card counts only its own
          var t0 = Math.max(0.2, C.each - 0.1), gap = Math.max(0.4, (C.land - t0) / 6), d = 0.5;
          for (var i = 0; i < 6; i++) {
            var at = t0 + i * gap;
            RS.travel(tl, req, RS.cliGo(i % 2), [[RS.srvIn(i % 2), d]], at);
            RS.tick(tl, n.cards[i % 2], Math.floor(i / 2), at + d);
          }
          var share = G.pill(svg, 540, 1478, "EACH SEES ONLY ITS SHARE", { align: "mid", size: 28 });
          RS.pop(tl, share, C.only - 0.1);
''')
FR["03-double"] = dict(note="With a limit of 100 (an example), one user gets 100 through each server: 200 in all.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var n = RS.net(top, lines, "cards", ["0 / 100", "100 / 100"]);
          RS.note(svg, RS.CX + RS.CW / 2, 1418, "end");
          RS.pulse(tl, n.cards, C.hundred - 0.1, 1.06);
          // one user's requests stream to both servers; both cards fill to the limit
          var t0 = C.user - 0.2;
          for (var i = 0; i < 6; i++) RS.travel(tl, req, RS.cliGo(i % 2), [[RS.srvIn(i % 2), 0.45]], t0 + i * 0.13);
          n.cards.forEach(function (c) { RS.tick(tl, c, 0, C.hundred2 - 0.1); });
          var got = G.pill(svg, 540, 1478, "200 GOT THROUGH · LIMIT 100", { align: "mid", size: 28 });
          RS.pop(tl, got, C.through - 0.1);
''')
FR["04-shared"] = dict(note="The fix: the two counters become one, kept in a fast in-memory store like Redis.", body='''
          var lines = el("g", {}, svg), mid = el("g", {}, svg), top = el("g", {}, svg);
          var n = RS.net(top, lines, "none");
          var st = RS.store(mid, "REDIS · IN MEMORY");
          var w = [], c = [];
          [0, 1].forEach(function (k) {
            var y0 = RS.SY[k];
            w.push(RS.seg(lines, [RS.SX + 50, y0], [RS.CX - RS.CW / 2, y0]));
            c.push(RS.card(top, RS.CX, y0, ["COUNTER"]));
          });
          // the two counters slide together into one; both servers now wire to it
          var tm = C.one - 0.1;
          [0, 1].forEach(function (k) {
            var y0 = RS.SY[k], x0 = RS.SX + 50, x1 = RS.CX - RS.CW / 2;
            tl.fromTo(c[k], { y: 0 }, { y: RS.STY - y0, duration: 0.6, ease: "power2.inOut", immediateRender: false }, tm);
            tl.fromTo(w[k], { attr: { d: "M" + x0 + " " + y0 + "L" + x1 + " " + y0 } },
              { attr: { d: "M" + x0 + " " + y0 + "L" + x1 + " " + RS.STY }, duration: 0.6, ease: "power2.inOut", immediateRender: false }, tm);
          });
          tl.fromTo(c[1], { opacity: 1 }, { opacity: 0, duration: 0.15, immediateRender: false }, tm + 0.48);
          // (the step tag already reads ONE SHARED COUNTER, so the pill says what changed)
          var one = G.pill(svg, 540, 1040, "BOTH SERVERS, ONE COUNT", { align: "mid", size: 30, h: 54 });
          RS.pop(tl, one, Math.max(tm + 0.65, C.counter - 0.1));
          // the store appears around the one counter
          tl.fromTo(st, { opacity: 0, scale: 0.94, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.45, ease: "power3.out" }, C.inmemory - 0.25);
          RS.pulse(tl, st.label, C.redis - 0.05, 1.08);
''')
FR["05-atomic"] = dict(note="Each request adds one to the user's key in one atomic step, so no two servers miscount.", body='''
          var lines = el("g", {}, svg), mid = el("g", {}, svg), top = el("g", {}, svg), fly = el("g", {}, svg);
          var n = RS.net(top, lines, "store");
          [n.cli, n.cw].forEach(function (g) { g.setAttribute("opacity", 0.4); });
          RS.store(mid, "REDIS · IN MEMORY");
          var kv = RS.kv(top, "user:42 · 10:31", ["57", "58", "59", "60", "61"]);
          RS.note(svg, RS.CX, 1332, "mid");
          // one request on each server: each adds one, one after the other
          var a = C.adds - 0.15;
          RS.tick(tl, kv, 0, RS.plus(tl, fly, 0, a, 0.5));
          RS.tick(tl, kv, 1, RS.plus(tl, fly, 1, a + 0.6, 0.5));
          RS.pulse(tl, kv.key, C.key - 0.1, 1.08);
          // (the step tag already reads ONE ATOMIC STEP; the pill names it: Redis INCR reads and adds in one go)
          var at = G.pill(svg, 540, 1040, "INCR: READ + ADD AT ONCE", { align: "mid", size: 30, h: 54 });
          RS.pop(tl, at, C.atomic - 0.15);
          // both servers at once: both ones still count
          var b = C.servers - 0.45;
          RS.plus(tl, fly, 0, b, 0.5);
          RS.plus(tl, fly, 1, b, 0.5);
          RS.tick(tl, kv, 2, b + 0.5);
          RS.tick(tl, kv, 3, b + 0.66, true);
          var ok = G.pill(svg, 540, 1478, "NO MISCOUNT", { align: "mid", size: 28, outline: true });
          RS.pop(tl, ok, C.miscount - 0.1);
''')
FR["06-down"] = dict(note="If the store goes down, decide up front: fail open (let traffic through) or fail closed (block it).", body='''
          var lines = el("g", {}, svg), mid = el("g", {}, svg), top = el("g", {}, svg);
          var n = RS.net(top, lines, "store");
          [n.cli, n.cw].forEach(function (g) { g.setAttribute("opacity", 0.4); });
          var st = RS.store(mid, "REDIS · IN MEMORY", true);
          var cnt = RS.card(top, RS.CX, RS.STY, ["COUNTER"]);
          var x = RS.cross(svg, RS.CX + 120, RS.ST.t - 6);
          RS.die(tl, st, C.down - 0.15);
          tl.fromTo([cnt, n.sw], { opacity: 1 }, { opacity: 0.35, duration: 0.35, immediateRender: false }, C.down - 0.15);
          tl.fromTo(x, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.down - 0.05);
          RS.pulse(tl, n.srv, C.decide - 0.05, 1.1);
          var open = G.pill(svg, 366, 1478, "FAIL OPEN · LET THROUGH", { align: "mid", size: 24, h: 42 });
          var shut = G.pill(svg, 745, 1478, "FAIL CLOSED · BLOCK", { align: "mid", size: 24, h: 42 });
          RS.pop(tl, open, C.through - 0.15);
          RS.pop(tl, shut, C.block - 0.15);
''')

CSS = '''
.cnt { font: 600 34px "Geist Mono", monospace; fill: #f2f2f0; letter-spacing: 0.02em; text-anchor: middle; }
.kv-k { font: 500 22px "Geist Mono", monospace; fill: #c9c9c7; letter-spacing: 0.02em; text-anchor: middle; }
.kv-v { font: 600 46px "Geist Mono", monospace; fill: #f2f2f0; text-anchor: middle; }
.exn { font: 500 22px "Geist Mono", monospace; fill: #8c8c8a; letter-spacing: 0.08em; }
.st { fill: #0b0b0b; stroke: #b9b9b7; stroke-width: 2.6; }
.st-dead { fill: #0b0b0b; stroke: #6e6e6c; stroke-width: 2.6; stroke-dasharray: 10 9; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"two": "two", "servers": "servers", "double": "double", "share": "share",
                                  "counter": "counter"}, {}),
    ("f02-local", "02-local.html", {"each": "each", "own": "own", "count": "count", "only": "only",
                                    "requests": "requests", "land": "land"}, {}),
    ("f03-double", "03-double.html", {"limit": "limit", "hundred": "hundred", "user": "user", "hundred2": "hundred",
                                      "through": "through", "each": "each"}, {}),
    ("f04-shared", "04-shared.html", {"fix": "fix", "one": "one", "shared": "shared", "counter": "counter",
                                      "inmemory": "in-memory", "store": "store", "redis": "redis"}, {}),
    ("f05-atomic", "05-atomic.html", {"adds": "adds", "key": "key", "atomic": "atomic", "servers": "servers",
                                      "miscount": "miscount"}, {}),
    ("f06-down", "06-down.html", {"store": "store", "down": "down", "decide": "decide", "through": "through",
                                  "block": "block"}, {}),
    ("f07-recap", "07-recap.html", {"counter": "counter", "shared": "shared", "every": "every", "server": "server",
                                    "limit": "limit", "holds": "holds", "however": "however"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n25": "twenty-five"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"servers", "double", "limit", "share", "counter"},
    {"own", "count", "only", "land"},
    {"limit", "hundred", "through", "each"},
    {"fix", "shared", "counter", "in-memory", "redis"},
    {"adds", "user's", "key", "atomic", "miscount"},
    {"store", "down", "decide", "through", "block"},
    {"counter", "every", "server", "limit", "holds"},
    {"save", "follow", "part", "twenty-five"},
]

EPISODE = "24"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["LOCAL", "DOUBLE", "SHARED", "ATOMIC", "DOWN"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one).
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in
                           enumerate(["COUNTING ALONE", "DOUBLE THE LIMIT", "ONE SHARED COUNTER", "ONE ATOMIC STEP",
                                      "IF THE STORE DIES"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("counter", 2), ("server", 0), ("limit", 1)]  # spoken name -> stage
'''

# build.py writes its own keys into every panel's CUES; a cue with one of these names would overwrite them.
RESERVED = {"in", "out", "dur", "xf", "last", "first", "line_end"}
_frames = ast.literal_eval(CONFIG[CONFIG.index("["):CONFIG.index("# Words")].strip())
for _cid, _tpl, _specs, _derived in _frames:
    for _name in list(_specs) + list(_derived):
        assert _name not in RESERVED and _name + "_e" not in RESERVED, (_cid, _name)
        assert _name.isidentifier(), (_cid, _name)

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["ONE COUNTER", "EVERY SERVER", "LIMIT HOLDS"], ["counter", "every", "limit"],
            "HOWEVER MANY YOU ADD", "however")
write_close(EP, 25, "twenty-five")
configure_build(EP, CONFIG)
add_css(EP, CSS)
print("ep24 templates written")
