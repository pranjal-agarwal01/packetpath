import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css

EP = "sd20-quiz-cache"

SCENE = r'''// Episode 20's picture (a quiz): your BROWSER, the nearest CDN EDGE and the ORIGIN server in a row.
// A request travels left to right only as far as it must; the first copy it finds answers.
var QC = (function () {
  var el = G.el, Y = 1300, BX = 220, EX = 540, OX = 860;

  function seg(parent, a, b, cls) {
    return el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: cls || "ln" }, parent);
  }
  // a browser window: card, top bar, three dots
  function browser(parent, x, y, label, w, h) {
    w = w || 200; h = h || 140;
    var g = el("g", {}, parent);
    el("rect", { x: x - w / 2, y: y - h / 2, width: w, height: h, rx: 12, class: "card-fg" }, g);
    el("path", { d: "M" + (x - w / 2) + " " + (y - h / 2 + 34) + "H" + (x + w / 2), class: "ln" }, g);
    [0, 1, 2].forEach(function (k) {
      el("circle", { cx: x - w / 2 + 22 + k * 20, cy: y - h / 2 + 17, r: 5, class: "dotf" }, g);
    });
    if (label) el("text", { x: x, y: y + h / 2 + 44, class: "lab-fg mid" }, g).textContent = label;
    return g;
  }
  // a server as a wireframe cube; g.hi brightens it
  function server(parent, x, y, s, label) {
    var g = el("g", {}, parent), B = G.box(G.iso({ ox: x, oy: y + s * 0.45, k: 1 }), [-s / 2, 0, -s / 2], [s, s, s]);
    G.wire(el("g", {}, g), B, { fill: true });
    var hi = el("g", { class: "hi", opacity: 0 }, g);
    G.wire(hi, B, { fill: true });
    if (label) el("text", { x: x, y: y + s * 0.45 + 44 + s * 0.2, class: "lab-fg mid" }, g).textContent = label;
    g.hi = hi;
    return g;
  }
  // the three in a row, with the links between them
  function row(parent, lines) {
    seg(lines, [BX + 100, Y], [EX - 62, Y], "ln-dim");
    seg(lines, [EX + 62, Y], [OX - 68, Y], "ln-dim");
    return {
      b: browser(parent, BX, Y, "BROWSER"),
      e: server(parent, EX, Y, 86, "CDN EDGE"),
      o: server(parent, OX, Y, 96, "ORIGIN")
    };
  }
  function qmark(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", {}, g);
    el("circle", { r: 26, class: "q-c" }, i);
    el("text", { x: 0, y: 11, class: "q-t" }, i).textContent = "?";
    return i;
  }
  function check(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", { opacity: 0 }, g);
    el("circle", { r: 20, class: "chk-c" }, i);
    el("path", { d: "M-8 0.5L-2.5 6.5L8.5 -6", class: "chk-m" }, i);
    return i;
  }
  // a stored copy: a small page with a folded corner
  function doc(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", { opacity: 0 }, g);
    el("path", { d: "M-17 -22H7L17 -12V22H-17Z", class: "doc" }, i);
    el("path", { d: "M-9 -4H9M-9 4H9M-9 12H5", class: "doc-l" }, i);
    return i;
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
  function punch(tl, node, t, s) {
    s = s || 1.15;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  function popIn(tl, node, t) {
    tl.fromTo(node, { opacity: 0, scale: 0.4, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, t);
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, t);
  }
  return { Y: Y, BX: BX, EX: EX, OX: OX, seg: seg, browser: browser, server: server, row: row, qmark: qmark,
    check: check, doc: doc, packet: packet, travel: travel, punch: punch, popIn: popIn, pop: pop };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): browser, CDN edge or origin server: who answers first?", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg);
          QC.row(top, lines);
          var qs = [QC.BX, QC.EX, QC.OX].map(function (x) { return QC.qmark(svg, x, 1172); });
          var who = G.pill(svg, 540, 1070, "WHO ANSWERS FIRST?", { align: "mid", size: 30, h: 54 });
          QC.punch(tl, who, C.first - 0.05, 1.08);
          QC.punch(tl, qs[0], C.browser - 0.05);
          QC.punch(tl, qs[1], C.cdn - 0.05);
          QC.punch(tl, qs[2], C.server - 0.05);
''')
FR["02-browser"] = dict(note="First the browser checks its own cache; a fresh copy means nothing leaves your device.", body='''
          var top = el("g", {}, svg);
          QC.browser(top, 540, 1240, "YOUR BROWSER", 380, 250);
          var cache = el("g", {}, top);
          el("rect", { x: 430, y: 1226, width: 220, height: 64, rx: 8, class: "card" }, cache);
          el("text", { x: 540, y: 1268, class: "lab-fg mid" }, cache).textContent = "CACHE";
          tl.fromTo(cache, { opacity: 0 }, { opacity: 1, duration: 0.3 }, C.cache - 0.15);
          var fresh = G.pill(svg, 520, 1060, "FRESH?", { align: "mid", size: 30, h: 54 });
          QC.pop(tl, fresh, C.fresh - 0.1);
          var ok = QC.check(svg, 616, 1060);
          QC.popIn(tl, ok, C.then - 0.1);
          var none = G.pill(svg, 540, 1460, "NOTHING LEAVES YOUR DEVICE", { align: "mid", size: 28, outline: true });
          QC.pop(tl, none, C.nothing - 0.05);
''')
FR["03-edge"] = dict(note="Expired? The request goes out to the CDN edge closest to you.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          QC.seg(lines, [QC.BX + 100, QC.Y], [QC.EX + 98, QC.Y], "ln");
          QC.browser(top, QC.BX, QC.Y, "BROWSER");
          var e = QC.server(top, QC.EX + 160, QC.Y, 96, "CDN EDGE");
          var exp = G.pill(svg, QC.BX, 1150, "EXPIRED", { align: "mid", size: 28, outline: true });
          QC.pop(tl, exp, C.expired - 0.1);
          QC.travel(tl, req, [QC.BX + 100, QC.Y], [[[QC.EX + 98, QC.Y], 0.6]], C.goes - 0.2);
          tl.fromTo(e.hi, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.edge - 0.1);
          var near = G.pill(svg, QC.EX + 160, 1150, "CLOSEST TO YOU", { align: "mid", size: 26 });
          QC.pop(tl, near, C.closest - 0.1);
''')
FR["04-hit"] = dict(note="The edge has a copy: it answers from nearby, and the origin never hears about it.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var r = QC.row(top, lines);
          var copy = QC.doc(svg, QC.EX, 1176);
          QC.popIn(tl, copy, C.copy - 0.15);
          tl.fromTo(r.e.hi, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.copy - 0.1);
          QC.travel(tl, req, [QC.EX - 62, QC.Y], [[[QC.BX + 100, QC.Y], 0.55]], C.answers - 0.1);
          var hit = G.pill(svg, 380, 1460, "HIT", { align: "mid", size: 28 });
          QC.pop(tl, hit, C.answers - 0.05);
          tl.fromTo(r.o, { opacity: 1 }, { opacity: 0.35, duration: 0.4, immediateRender: false }, C.server - 0.1);
          var never = G.pill(svg, QC.OX, 1176, "NEVER ASKED", { align: "mid", size: 24, outline: true });
          QC.pop(tl, never, C.never - 0.05);
''')
FR["05-origin"] = dict(note="Only on a miss does the request travel all the way to the origin server.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var r = QC.row(top, lines);
          var only = G.pill(svg, 540, 1070, "ONLY ON A MISS", { align: "mid", size: 30, h: 54 });
          QC.pop(tl, only, C.only - 0.1);
          var miss = G.pill(svg, QC.EX, 1176, "MISS", { align: "mid", size: 26, outline: true });
          QC.pop(tl, miss, C.miss - 0.1);
          QC.travel(tl, req, [QC.BX + 100, QC.Y], [[[QC.EX - 62, QC.Y], 0.45], [[QC.EX + 62, QC.Y], 0.12], [[QC.OX - 68, QC.Y], 0.5]], C.travel - 0.25);
          tl.fromTo(r.o.hi, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.origin - 0.1);
''')
FR["06-keep"] = dict(note="The origin answers; the edge keeps a copy, so the next person nearby gets it fast.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var r = QC.row(top, lines);
          QC.travel(tl, req, [QC.OX - 68, QC.Y], [[[QC.EX + 62, QC.Y], 0.45], [[QC.EX - 62, QC.Y], 0.12], [[QC.BX + 100, QC.Y], 0.45]], C.answers - 0.3);
          var copy = QC.doc(svg, QC.EX, 1176);
          QC.popIn(tl, copy, C.keeps - 0.1);
          tl.fromTo(r.e.hi, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.keeps - 0.05);
          var next = G.pill(svg, 540, 1070, "NEXT USER NEARBY: FAST", { align: "mid", size: 28 });
          QC.pop(tl, next, C.next - 0.1);
''')

CSS = '''
.q-c { fill: #050505; stroke: #f2f2f0; stroke-width: 2.6; }
.q-t { font: 600 32px "Geist Mono", monospace; fill: #f2f2f0; text-anchor: middle; }
.doc { fill: #f2f2f0; stroke: none; }
.doc-l { stroke: #050505; stroke-width: 2.6; stroke-linecap: round; fill: none; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"who": "who", "answers": "answers", "first": "first", "browser": "browser",
                                  "cdn": "cdn", "server": "server"}, {}),
    ("f02-browser", "02-browser.html", {"browser": "browser", "cache": "cache", "fresh": "fresh", "then": "then",
                                        "nothing": "nothing", "device": "device"}, {}),
    ("f03-edge", "03-edge.html", {"expired": "expired", "request": "request", "goes": "goes", "edge": "edge",
                                  "closest": "closest"}, {}),
    ("f04-hit", "04-hit.html", {"edge": "edge", "copy": "copy", "answers": "answers", "nearby": "nearby",
                                "server": "server", "never": "never"}, {}),
    ("f05-origin", "05-origin.html", {"only": "only", "miss": "miss", "travel": "travel", "origin": "origin",
                                      "server": "server"}, {}),
    ("f06-keep", "06-keep.html", {"server": "server", "answers": "answers", "edge": "edge", "keeps": "keeps",
                                  "copy": "copy", "next": "next", "fast": "fast"}, {}),
    ("f07-recap", "07-recap.html", {"browser": "browser", "cdn": "cdn", "server": "server", "closest": "closest",
                                    "right": "right"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n21": "twenty-one"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"answers", "first", "browser", "cdn", "server"},
    {"browser", "cache", "fresh", "nothing", "leaves"},
    {"expired", "cdn", "edge", "closest"},
    {"edge", "copy", "nearby", "never"},
    {"miss", "origin", "server"},
    {"edge", "keeps", "copy", "next", "fast"},
    {"browser", "cdn", "server", "closest", "copy", "wins"},
    {"save", "follow", "part", "twenty-one"},
]

EPISODE = "20"
STAGES = ["BROWSER", "EDGE", "HIT", "ORIGIN", "KEEP"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = True  # a quiz: strip labels read "?" until each stage lights, so the cover doesn't give the answer
# Step tag per frame (the recap and close share one); quiz steps don't name themselves early.
TAGS = ["THE QUESTION"] + ["STEP 0%d" % (k + 1) for k in range(5)] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("browser", 0), ("cdn", 1), ("server", 3)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["BROWSER", "CDN", "SERVER"], ["browser", "cdn", "server"], "CLOSEST COPY WINS", "closest")
write_close(EP, 21, "twenty-one")
configure_build(EP, CONFIG)
add_css(EP, CSS)

# Quiz: the dim strip label is "?" when CUES.hide is set (the lit label keeps the real name).
chrome = EPS / EP / "src" / "chrome.tpl"
c = chrome.read_text(encoding="utf-8")
a = "t0.textContent = CUES.stages[k];"
if a in c:
    c = c.replace(a, 't0.textContent = CUES.hide ? "?" : CUES.stages[k];')
    chrome.write_text(c, encoding="utf-8")
build = EPS / EP / "tools" / "build.py"
b = build.read_text(encoding="utf-8")
if '"hide": HIDE' not in b:
    a = '        "episode": EPISODE,\n    }'
    assert a in b
    b = b.replace(a, '        "episode": EPISODE,\n        "hide": HIDE,\n    }')
    build.write_text(b, encoding="utf-8")
print("ep20 templates written")
