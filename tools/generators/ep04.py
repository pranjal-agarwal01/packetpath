import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css

EP = "sd04-cdn"

SCENE = r'''// Episode 04's picture: one ORIGIN server far away, EDGE servers in three cities, and YOU.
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
'''

FRAMES = {}
FRAMES["01-hook"] = dict(note="Hook (and the cover): you, and the origin server an ocean away. How is it instant?", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg);
          CD.seg(lines, [236, 1345], CD.ORIGIN, "dash");
          CD.origin(top);
          var ph = CD.phone(top, 200, 1390, 74, 120, "YOU");
          var far = G.pill(svg, 470, 1168, "AN OCEAN AWAY", { align: "mid", size: 26, outline: true });
          var how = G.pill(svg, 590, 1455, "HOW?", { align: "mid", size: 40, h: 64 });
          CD.pulse(tl, far, C.ocean);
          CD.pulse(tl, ph.play, C.instantly);
          CD.pulse(tl, how, C.how);
''')
FRAMES["02-far"] = dict(note="Without a CDN: every viewer pulls from the one faraway origin. Slow.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          CD.origin(top);
          var ys = [1060, 1220, 1380];
          var ls = ys.map(function (y) { return CD.seg(lines, [230, y], CD.ORIGIN, "dash"); });
          ys.forEach(function (y) { CD.phone(top, 200, y, 56, 92); });
          el("text", { x: 200, y: 1462, class: "lab-fg mid" }, top).textContent = "VIEWERS";
          ls.forEach(function (l, i) { tl.fromTo(l, { opacity: 0.3 }, { opacity: 1, duration: 0.3 }, C.every + i * 0.1); });
          ys.forEach(function (y, i) { CD.travel(tl, req, CD.ORIGIN, [[[240, y], 1.7]], C.pull - 0.1 + i * 0.25); });
          var slow = G.pill(svg, 540, 1250, "SLOW", { align: "mid", size: 28 });
          tl.fromTo(slow, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, C.slow - 0.05);
''')
FRAMES["03-edge"] = dict(note="A CDN puts copies on edge servers in many cities.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          CD.origin(top);
          var ls = CD.EDGES.map(function (e) { return CD.seg(lines, CD.ORIGIN, e, "ln-dim"); });
          var es = [0, 1, 2].map(function (k) { return CD.edge(top, k); });
          var its = [0, 1, 2].map(function (k) { return CD.item(top, k); });
          es.forEach(function (g, k) { tl.fromTo(g, { opacity: 0, y: 18 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, C.edge - 0.2 + k * 0.15); });
          ls.forEach(function (l, k) { tl.fromTo(l, { opacity: 0 }, { opacity: 1, duration: 0.3 }, C.edge + k * 0.15); });
          CD.EDGES.forEach(function (e, k) {
            var t = CD.travel(tl, req, CD.ORIGIN, [[e, 0.45]], C.cities - 0.1 + k * 0.12);
            tl.fromTo(its[k], { opacity: 0, y: -8 }, { opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }, t - 0.08);
          });
          var cdn = G.pill(svg, 540, 1458, "CDN · CONTENT DELIVERY NETWORK", { align: "mid", size: 26 });
          tl.fromTo(cdn, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, C.cdn - 0.05);
''')
FRAMES["04-near"] = dict(note="Your request goes to a nearby edge, not the faraway origin.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var og = CD.origin(top);
          CD.EDGES.forEach(function (e) { CD.seg(lines, CD.ORIGIN, e, "ln-dim"); });
          var near = CD.seg(lines, [236, 1360], CD.EDGES[0], "ln");
          [0, 1, 2].forEach(function (k) { CD.edge(top, k); CD.item(top, k).setAttribute("opacity", 1); });
          var ph = CD.phone(top, 200, 1390, 74, 120, "YOU");
          var tag = G.pill(svg, 330, 1185, "NEARBY EDGE", { align: "mid", size: 26 });
          tl.fromTo(tag, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, C.nearby - 0.05);
          var t = CD.travel(tl, req, [236, 1350], [[CD.EDGES[0], 0.35]], C.request - 0.1);
          CD.travel(tl, req, CD.EDGES[0], [[[236, 1350], 0.35]], Math.max(t + 0.15, C.short - 0.2));
          tl.fromTo(og, { opacity: 1 }, { opacity: 0.35, duration: 0.35, immediateRender: false }, C.origin - 0.1);
          CD.pulse(tl, ph.play, C.fast);
''')
FRAMES["05-miss"] = dict(note="Edge miss: it fetches from the origin once, then keeps a copy for everyone nearby.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          CD.origin(top);
          var ls = CD.EDGES.map(function (e) { return CD.seg(lines, CD.ORIGIN, e, "ln-dim"); });
          var lit = CD.seg(lines, CD.ORIGIN, CD.EDGES[0], "ln-fg"); lit.setAttribute("opacity", 0);
          CD.seg(lines, [236, 1360], CD.EDGES[0], "ln");
          [0, 1, 2].forEach(function (k) { CD.edge(top, k); });
          var mine = CD.item(top, 0);
          CD.item(top, 1).setAttribute("opacity", 1); CD.item(top, 2).setAttribute("opacity", 1);
          CD.phone(top, 200, 1390, 74, 120, "YOU");
          var no = CD.cross(svg, 392, 1228);
          tl.fromTo(no, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.yet - 0.1);
          tl.fromTo(lit, { opacity: 0 }, { opacity: 1, duration: 0.15, immediateRender: false }, C.fetches - 0.1);
          var t = CD.travel(tl, req, CD.ORIGIN, [[CD.EDGES[0], 0.6]], C.fetches - 0.05);
          var once = G.pill(svg, 590, 1150, "ONLY ONCE", { align: "mid", size: 26 });
          tl.fromTo(once, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, C.once - 0.05);
          tl.fromTo(mine, { opacity: 0, y: -8 }, { opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }, Math.max(t - 0.05, C.keeps - 0.1));
          tl.fromTo(no, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, Math.max(t - 0.05, C.keeps - 0.1));
          tl.fromTo(lit, { opacity: 1 }, { opacity: 0, duration: 0.3, immediateRender: false }, C.keeps + 0.2);
          CD.travel(tl, req, CD.EDGES[0], [[[236, 1350], 0.3]], C.everyone - 0.1);
          CD.travel(tl, req, CD.EDGES[0], [[[236, 1350], 0.3]], C.everyone + 0.3);
''')
FRAMES["06-chunks"] = dict(note="Videos come in small chunks, so playback starts before the whole file arrives.", css='''        .chunk { fill: #f2f2f0; }
        .chunk-o { fill: none; stroke: #5e5e5c; stroke-width: 2; }
''', body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          CD.seg(lines, [236, 1360], CD.EDGES[0], "ln");
          CD.edge(top, 0); CD.item(top, 0).setAttribute("opacity", 1);
          var ph = CD.phone(top, 200, 1390, 74, 120, "YOU");
          // the playback bar inside the phone
          el("path", { d: "M176 1432H224", class: "bar-t", style: "stroke-width:6" }, top);
          var bar = el("path", { d: "M176 1432H224", class: "bar-f", style: "stroke-width:6",
            "stroke-dasharray": "48 48", "stroke-dashoffset": 48 }, top);
          // the whole file as one strip, then as chunks
          var N = 6, W = 76, G0 = 6, X0 = 430, Y = 1080;
          el("text", { x: X0, y: Y - 22, class: "lab" }, top).textContent = "VIDEO FILE";
          var chunks = [];
          for (var k = 0; k < N; k++) {
            var g = el("g", {}, top);
            el("rect", { x: X0 + k * (W + G0), y: Y, width: W, height: 44, rx: 6, class: "chunk-o" }, g);
            var f = el("rect", { x: X0 + k * (W + G0), y: Y, width: W, height: 44, rx: 6, class: "chunk" }, g);
            chunks.push({ g: g, f: f, x: X0 + k * (W + G0) + W / 2 });
          }
          chunks.forEach(function (c, k) {
            tl.fromTo(c.g, { x: 0 }, { x: (k - 2.5) * 10, duration: 0.4, ease: "power2.out" }, C.chunks - 0.1);
          });
          var cut = G.pill(svg, 660, 1180, "SMALL CHUNKS", { align: "mid", size: 26 });
          tl.fromTo(cut, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, C.chunks);
          // chunks flow edge -> phone one after another; playback starts after the first
          var t0 = C.playback - 0.6;
          chunks.forEach(function (c, k) {
            var t = t0 + k * 0.42;
            tl.fromTo(c.f, { opacity: 1 }, { opacity: 0.15, duration: 0.2, immediateRender: false }, t);
            CD.travel(tl, req, [c.x, 1102], [[CD.EDGES[0], 0.3], [[236, 1350], 0.3]], t);
          });
          tl.fromTo(bar, { attr: { "stroke-dashoffset": 48 } }, { attr: { "stroke-dashoffset": 0 }, duration: Math.max(1.2, C.arrives_e - t0), ease: "none", immediateRender: false }, t0 + 0.6);
          CD.pulse(tl, ph.play, t0 + 0.6);
''')

CSS = '''
.play { fill: #f2f2f0; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"ocean": "ocean", "instantly": "instantly", "how": "how"}, {}),
    ("f02-far", "02-far.html", {"every": "every", "pull": "pull", "faraway": "faraway", "slow": "slow"}, {}),
    ("f03-edge", "03-edge.html", {"cdn": "cdn", "copies": "copies", "edge": "edge", "cities": "cities", "world": "world"}, {}),
    ("f04-near", "04-near.html", {"request": "request", "nearby": "nearby", "origin": "origin", "short": "short",
                                  "fast": "fast"}, {}),
    ("f05-miss", "05-miss.html", {"yet": "yet", "fetches": "fetches", "once": "once", "keeps": "keeps",
                                  "everyone": "everyone"}, {}),
    ("f06-chunks", "06-chunks.html", {"chunks": "chunks", "playback": "playback", "whole": "whole", "arrives": "arrives"}, {}),
    ("f07-recap", "07-recap.html", {"origin": "origin", "edge": "edge", "nearby": "nearby", "chunks": "chunks",
                                    "cdn": "cdn"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow", "five": "five"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"ocean", "instantly"},
    {"every", "faraway", "slow"},
    {"cdn", "copies", "edge", "servers", "cities"},
    {"nearby", "edge", "short", "fast"},
    {"origin", "once", "copy"},
    {"small", "chunks", "playback"},
    {"origin", "edge", "nearby", "copy", "small", "chunks", "cdn"},
    {"save", "follow", "part", "five"},
]

EPISODE = "04"
STAGES = ["FAR", "EDGE", "NEAR", "MISS", "CHUNKS"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
# Step tag per frame (the recap and close share one).
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(STAGES)] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("origin", 0), ("edge", 1), ("nearby", 2), ("chunks", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FRAMES)
write_recap(EP, ["ORIGIN", "EDGE", "NEARBY COPY", "SMALL CHUNKS"], ["origin", "edge", "nearby", "chunks"],
            "THAT'S HOW A CDN WORKS", "cdn")
write_close(EP, 5, "five")
configure_build(EP, CONFIG)
add_css(EP, CSS)
print("ep04 templates written")
