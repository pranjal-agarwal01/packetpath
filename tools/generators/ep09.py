import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css

EP = "sd09-consistent-hashing"

SCENE = r'''// Episode 09's pictures: a row of cache servers with keys wired to them (hash mod N), then the same servers
// and keys on one ring, where each key belongs to the first server clockwise.
var CH = (function () {
  var el = G.el;
  var ROWX = [210, 375, 540, 705, 870], ROWY = 1330;
  var RC = [540, 1225], RR = 192;

  // a server in the row: a small wireframe box with its index underneath
  function server(parent, k, cls) {
    var g = el("g", cls ? { class: cls } : {}, parent);
    G.wire(g, G.box(G.iso({ ox: ROWX[k], oy: ROWY, k: 1 }), [-30, 0, -30], [60, 60, 60]), { fill: true });
    el("text", { x: ROWX[k], y: ROWY + 70, class: cls === "dead" ? "lab mid" : "lab-fg mid" }, g).textContent = "S" + k;
    return g;
  }
  // a key dot above the row at x, wired to server k
  function wireTo(parent, x, y, k, cls) {
    return el("path", { d: "M" + x + " " + (y + 12) + "L" + ROWX[k] + " " + (ROWY - 46), class: cls || "ln-dim" }, parent);
  }
  function dot(parent, x, y, cls) {
    return el("circle", { cx: x, cy: y, r: 10, class: cls || "kdot" }, parent);
  }
  // ring geometry: angle in degrees, clockwise from the top
  function pt(a, r) {
    var t = a * Math.PI / 180, rr = r == null ? RR : r;
    return [RC[0] + rr * Math.sin(t), RC[1] - rr * Math.cos(t)];
  }
  function arc(a0, a1, r) {
    var p = pt(a0, r), q = pt(a1, r), large = (a1 - a0) % 360 > 180 ? 1 : 0, rr = r == null ? RR : r;
    return "M" + p[0].toFixed(1) + " " + p[1].toFixed(1) + "A" + rr + " " + rr + " 0 " + large + " 1 " + q[0].toFixed(1) + " " + q[1].toFixed(1);
  }
  function ring(parent) {
    return el("circle", { cx: RC[0], cy: RC[1], r: RR, class: "ring-l" }, parent);
  }
  // a server on the ring: a square node with its name outside the ring
  function node(parent, a, name, cls) {
    var g = el("g", cls ? { class: cls } : {}, parent), p = pt(a), q = pt(a, RR + 56);
    el("rect", { x: p[0] - 24, y: p[1] - 24, width: 48, height: 48, rx: 8, class: "nd-box" }, g);
    el("path", { d: "M" + (p[0] - 11) + " " + (p[1] - 6) + "H" + (p[0] + 11) + "M" + (p[0] - 11) + " " + (p[1] + 6) + "H" + (p[0] + 11), class: "nd-in" }, g);
    el("text", { x: q[0].toFixed(1), y: (q[1] + 10).toFixed(1), class: "lab-fg mid" }, g).textContent = name;
    return g;
  }
  function rdot(parent, a, cls) {
    var p = pt(a);
    return el("circle", { cx: p[0].toFixed(1), cy: p[1].toFixed(1), r: 10, class: cls || "kdot" }, parent);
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
  function pulse(tl, node, t, s) {
    s = s || 1.1;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  // swap a pill for another in the same place
  function swap(tl, a, b, t) {
    hide(tl, a, t - 0.15, 0.15);
    tl.fromTo(b, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, t);
  }
  return { server: server, wireTo: wireTo, dot: dot, pt: pt, arc: arc, ring: ring, node: node, rdot: rdot, pop: pop,
    show: show, hide: hide, pulse: pulse, swap: swap, ROWX: ROWX, ROWY: ROWY, RC: RC, RR: RR };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): keys wired to four cache servers by hash mod N; a fifth arrives and 8 of 10 keys move.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg);
          // hash values chosen so that exactly 8 of the 10 keys change server going from mod 4 to mod 5
          var H = [7, 12, 3, 18, 25, 9, 14, 21, 30, 16], KY = 1120;
          [0, 1, 2, 3].forEach(function (k) { CH.server(top, k); });
          var nw = CH.server(top, 4, "dead"), on = CH.server(top, 4);
          on.setAttribute("opacity", 0);
          H.forEach(function (h, i) {
            var x = 200 + i * 75, a = h % 4, b = h % 5;
            var old = CH.wireTo(lines, x, KY, a);
            var d = CH.dot(top, x, KY), lit = CH.dot(top, x, KY, "kdot-on");
            lit.setAttribute("opacity", 0);
            if (a === b) return;
            var nu = CH.wireTo(lines, x, KY, b, "ln-fg");
            nu.setAttribute("opacity", 0);
            CH.hide(tl, old, C.eighty - 0.1 + i * 0.04, 0.2);
            CH.show(tl, nu, C.eighty + i * 0.04, 0.25);
            CH.show(tl, lit, C.eighty + i * 0.04, 0.2);
          });
          CH.show(tl, on, C.server - 0.1, 0.3);
          CH.hide(tl, nw, C.server - 0.1, 0.3);
          var pct = G.pill(svg, 540, 1050, "80% OF KEYS MOVE", { align: "mid", size: 28 });
          CH.pop(tl, pct, C.eighty - 0.05);
          var rg = G.pill(svg, 540, 1478, "UNLESS: A RING", { align: "mid", size: 28, outline: true });
          CH.pop(tl, rg, C.ring - 0.15);
''')
FR["02-modn"] = dict(note="The simple way: hash the key, mod the number of servers, and that's its server.", body='''
          var top = el("g", {}, svg), mv = el("g", {}, svg);
          var ss = [0, 1, 2, 3].map(function (k) { return CH.server(top, k); });
          var hi = el("g", { class: "hi", opacity: 0 }, top);
          G.wire(hi, G.box(G.iso({ ox: CH.ROWX[3], oy: CH.ROWY, k: 1 }), [-30, 0, -30], [60, 60, 60]), { fill: true });
          var a = G.pill(svg, 540, 1080, "hash(key) = 7", { align: "mid", size: 30 });
          var b = G.pill(svg, 540, 1080, "7 mod 4 = 3", { align: "mid", size: 30 });
          CH.pop(tl, a, C.hash - 0.1);
          CH.swap(tl, a, b, C.mod);
          var k = CH.dot(mv, 540, 1150, "kdot-on");
          tl.fromTo(k, { opacity: 0 }, { opacity: 1, duration: 0.2 }, C.hash);
          tl.fromTo(k, { x: 0, y: 0 }, { x: CH.ROWX[3] - 540, y: CH.ROWY - 60 - 1150, duration: 0.55, ease: "power1.inOut", immediateRender: false }, C.servers - 0.3);
          CH.show(tl, hi, C.servers + 0.2, 0.3);
''')
FR["03-move"] = dict(note="Four servers to five: four in five keys change server, and the cache goes cold.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg);
          var H = [7, 12, 3, 18, 25], XS = [290, 415, 540, 665, 790], KY = 1150;
          [0, 1, 2, 3].forEach(function (k) { CH.server(top, k); });
          var s5 = CH.server(top, 4);
          tl.fromTo(s5, { opacity: 0, y: -30 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, C.f5 - 0.1);
          H.forEach(function (h, i) {
            var x = XS[i], a = h % 4, b = h % 5;
            var old = CH.wireTo(lines, x, KY, a);
            CH.dot(top, x, KY);
            if (a === b) return;
            var nu = CH.wireTo(lines, x, KY, b, "ln-fg"), lit = CH.dot(top, x, KY, "kdot-on");
            nu.setAttribute("opacity", 0); lit.setAttribute("opacity", 0);
            CH.hide(tl, old, C.n4 - 0.1 + i * 0.08, 0.2);
            CH.show(tl, nu, C.n4 + i * 0.08, 0.25);
            CH.show(tl, lit, C.n4 + i * 0.08, 0.2);
          });
          var m4 = G.pill(svg, 540, 1060, "hash mod 4", { align: "mid", size: 30 });
          var m5 = G.pill(svg, 540, 1060, "hash mod 5", { align: "mid", size: 30 });
          CH.swap(tl, m4, m5, C.f5);
          var mv = G.pill(svg, 540, 1478, "4 IN 5 KEYS MOVE", { align: "mid", size: 28 });
          var cold = G.pill(svg, 540, 1478, "CACHE GOES COLD", { align: "mid", size: 28, outline: true });
          CH.pop(tl, mv, C.move - 0.1);
          CH.swap(tl, mv, cold, C.cold - 0.1);
''')
# key angles on the ring; server angles
KEYS = "[50, 80, 130, 160, 190, 235, 250, 320, 345]"
SRV = "[[30, \"S0\"], [110, \"S1\"], [220, \"S2\"], [300, \"S3\"]]"
FR["04-ring"] = dict(note="Consistent hashing puts the servers on a ring, and every key on the same ring.", body='''
          var top = el("g", {}, svg);
          var r = CH.ring(top);
          var KEYS = %s, SRV = %s;
          var ns = SRV.map(function (s) { return CH.node(top, s[0], s[1]); });
          var ks = KEYS.map(function (a) { return CH.rdot(top, a); });
          ns.forEach(function (n, i) { tl.fromTo(n, { opacity: 0, scale: 0.6, transformOrigin: "50%% 50%%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.servers - 0.1 + i * 0.12); });
          ks.forEach(function (k, i) { tl.fromTo(k, { opacity: 0 }, { opacity: 1, duration: 0.25 }, C.key - 0.1 + i * 0.07); });
          var one = G.pill(svg, 540, 1478, "SERVERS + KEYS, ONE RING", { align: "mid", size: 28 });
          CH.pop(tl, one, C.same - 0.1);
''' % (KEYS, SRV))
FR["05-clockwise"] = dict(note="Each key walks clockwise to the first server it meets: that's its home.", body='''
          var top = el("g", {}, svg), trail = el("g", {}, svg), mv = el("g", {}, svg);
          CH.ring(top);
          var KEYS = %s, SRV = %s;
          SRV.forEach(function (s) { CH.node(top, s[0], s[1]); });
          KEYS.forEach(function (a) { if (a !== 130) CH.rdot(top, a); });
          var path = el("path", { d: CH.arc(130, 210), class: "trail" }, trail);
          var k = CH.rdot(mv, 130, "kdot-on");
          var S = { a: 130 };
          function place() { var p = CH.pt(S.a); k.setAttribute("cx", p[0].toFixed(1)); k.setAttribute("cy", p[1].toFixed(1)); }
          G.draw(tl, path, C.clockwise - 0.1, 1.1, "power1.inOut");
          tl.fromTo(S, { a: 130 }, { a: 210, duration: 1.1, ease: "power1.inOut", onUpdate: place, immediateRender: false }, C.clockwise - 0.1);
          var home = G.pill(svg, 540, 1478, "THAT'S ITS HOME: S2", { align: "mid", size: 28 });
          CH.pop(tl, home, C.home - 0.15);
''' % (KEYS, SRV))
FR["06-add"] = dict(note="Add a fifth server: only the keys in its slice move. The rest stay put.", body='''
          var hi = el("g", {}, svg), top = el("g", {}, svg);
          CH.ring(top);
          var KEYS = %s, SRV = %s;
          SRV.forEach(function (s) { CH.node(top, s[0], s[1]); });
          var slice = el("path", { d: CH.arc(220, 270), class: "slice" }, hi);
          slice.setAttribute("opacity", 0);
          var s4 = CH.node(top, 270, "S4");
          tl.fromTo(s4, { opacity: 0, scale: 0.6, transformOrigin: "50%% 50%%" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }, C.fifth - 0.1);
          KEYS.forEach(function (a) {
            var d = CH.rdot(top, a);
            if (a > 220 && a <= 270) {
              var lit = CH.rdot(top, a, "kdot-on");
              lit.setAttribute("opacity", 0);
              CH.show(tl, lit, C.slice, 0.25);
            }
          });
          CH.show(tl, slice, C.slice - 0.1, 0.3);
          var only = G.pill(svg, 540, 1478, "ONLY ITS SLICE MOVES", { align: "mid", size: 28 });
          var rest = G.pill(svg, 540, 1478, "THE REST STAY PUT", { align: "mid", size: 28, outline: true });
          CH.pop(tl, only, C.slice - 0.05);
          CH.swap(tl, only, rest, C.rest - 0.05);
''' % (KEYS, SRV))

CSS = '''
.kdot { fill: #6e6e6c; }
.kdot-on { fill: #f2f2f0; }
.ring-l { fill: none; stroke: #5e5e5c; stroke-width: 3; }
.nd-box { fill: #0b0b0b; stroke: #f2f2f0; stroke-width: 2.6; }
.nd-in { stroke: #8c8c8a; stroke-width: 3; stroke-linecap: round; fill: none; }
.trail { fill: none; stroke: #f2f2f0; stroke-width: 4; stroke-linecap: round; }
.slice { fill: none; stroke: #f2f2f0; stroke-width: 9; stroke-linecap: round; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"add": "add", "server": "server", "eighty": "eighty", "move": "move",
                                  "unless": "unless", "ring": "ring"}, {}),
    ("f02-modn", "02-modn.html", {"simple": "simple", "picks": "picks", "hash": "hash", "mod": "mod",
                                  "number": "number", "servers": "servers"}, {}),
    ("f03-move", "03-move.html", {"f4": "four", "f5": "five", "n4": "four", "move": "move", "cold": "cold"}, {}),
    ("f04-ring", "04-ring.html", {"consistent": "consistent", "servers": "servers", "ring": "ring", "every": "every",
                                  "key": "key", "same": "same"}, {}),
    ("f05-clockwise", "05-clockwise.html", {"key": "key", "clockwise": "clockwise", "first": "first",
                                            "meets": "meets", "home": "home"}, {}),
    ("f06-add", "06-add.html", {"fifth": "fifth", "only": "only", "slice": "slice", "move": "move", "rest": "rest",
                                "put": "put"}, {}),
    ("f07-recap", "07-recap.html", {"ring": "ring", "clockwise": "clockwise", "small": "small", "cold": "cold"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow", "ten": "ten"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"eighty", "percent", "move", "unless", "ring"},
    {"hash", "mod", "number", "servers"},
    {"four", "five", "move", "cold"},
    {"consistent", "hashing", "ring", "key"},
    {"clockwise", "first", "server", "home"},
    {"fifth", "only", "slice", "rest"},
    {"ring", "clockwise", "small", "moves", "cold"},
    {"save", "follow", "part", "ten"},
]

EPISODE = "09"
STAGES = ["MOD N", "MOVE", "RING", "CLOCKWISE", "ADD"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
# Step tag per frame (the recap and close share one).
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(STAGES)] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("ring", 2), ("clockwise", 3), ("small", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["RING", "CLOCKWISE", "SMALL MOVES"], ["ring", "clockwise", "small"], "GROW WITHOUT GOING COLD", "cold")
write_close(EP, 10, "ten")
configure_build(EP, CONFIG)
add_css(EP, CSS)
print("ep09 templates written")
