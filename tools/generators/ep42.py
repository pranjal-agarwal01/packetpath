import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS, tighten_recap

EP = "sd42-latency-numbers"

# The numbers are the well-known approximate table (Jeff Dean / Peter Norvig): memory ~100 ns, SSD random read
# ~100-150 us, data-center round trip ~0.5 ms, disk seek ~10 ms, California-Europe round trip ~150 ms. Every step
# panel says APPROXIMATE.
SCENE = KIT + r'''// Episode 42's picture: one log-scale ruler from 1 ns to 1 s that every step marks, under a small picture of the
// thing being timed (a memory stick, an SSD, two servers, a disk, two places across an ocean).
var LT = (function () {
  var el = G.el, X0 = 150, X1 = 930;
  function xAt(ns) { return X0 + (X1 - X0) * Math.log(ns) / Math.log(1e9); }
  // the ruler: a track, decade ticks, labels at 1 ns, 1 us, 1 ms, 1 s; g.mark(ns) adds a lit marker
  function ruler(parent, y) {
    var g = el("g", {}, parent);
    el("path", { d: "M" + X0 + " " + y + "H" + X1, class: "bar-t" }, g);
    for (var d = 0; d <= 9; d++) {
      var x = X0 + (X1 - X0) * d / 9;
      el("path", { d: "M" + x + " " + (y - (d % 3 ? 8 : 16)) + "V" + (y + (d % 3 ? 8 : 16)), class: d % 3 ? "ln" : "ln-fg" }, g);
    }
    [["1 ns", 0], ["1 µs", 3], ["1 ms", 6], ["1 s", 9]].forEach(function (r) {
      K.txt(g, X0 + (X1 - X0) * r[1] / 9, y + 56, r[0], "lab mid sm");
    });
    g.mark = function (ns, cls) {
      var m = el("g", {}, g), x = xAt(ns);
      el("path", { d: "M" + x + " " + (y - 30) + "V" + (y + 12), class: cls || "lt-mark" }, m);
      el("circle", { cx: x, cy: y - 34, r: 9, class: "fg" }, m);
      return m;
    };
    g.fill = function (ns) { return el("path", { d: "M" + X0 + " " + y + "H" + xAt(ns).toFixed(1), class: "bar-f" }, g); };
    return g;
  }
  // a memory stick: a long board with chips and gold-finger teeth
  function ram(parent, cx, cy) {
    var g = el("g", {}, parent);
    el("rect", { x: cx - 230, y: cy - 50, width: 460, height: 100, rx: 8, class: "card-fg" }, g);
    for (var i = 0; i < 6; i++) el("rect", { x: cx - 200 + i * 70, y: cy - 30, width: 50, height: 40, rx: 4, class: "lt-chip" }, g);
    for (var j = 0; j < 22; j++) el("path", { d: "M" + (cx - 210 + j * 20) + " " + (cy + 38) + "V" + (cy + 48), class: "ln" }, g);
    return g;
  }
  // an SSD: a flat card with a controller chip and a label stripe
  function ssd(parent, cx, cy) {
    var g = el("g", {}, parent);
    el("rect", { x: cx - 170, y: cy - 70, width: 340, height: 140, rx: 14, class: "card-fg" }, g);
    el("rect", { x: cx - 140, y: cy - 40, width: 90, height: 80, rx: 6, class: "lt-chip" }, g);
    el("path", { d: "M" + (cx - 20) + " " + (cy - 20) + "H" + (cx + 130) + "M" + (cx - 20) + " " + (cy + 10) + "H" + (cx + 100), class: "ln" }, g);
    return g;
  }
  // a spinning disk: platter, spindle, arm
  function disk(parent, cx, cy) {
    var g = el("g", {}, parent);
    el("circle", { cx: cx, cy: cy, r: 95, class: "card-fg" }, g);
    el("circle", { cx: cx, cy: cy, r: 55, class: "ln" }, g);
    el("circle", { cx: cx, cy: cy, r: 10, class: "fg" }, g);
    g.arm = el("path", { d: "M" + (cx + 150) + " " + (cy + 80) + "L" + (cx + 40) + " " + (cy - 40), class: "lt-arm" }, g);
    el("circle", { cx: cx + 150, cy: cy + 80, r: 12, class: "fg" }, g);
    return g;
  }
  return { ruler: ruler, ram: ram, ssd: ssd, disk: disk, xAt: xAt };
})();
'''

APPROX = '''K.txt(svg, 930, 1478, "APPROXIMATE", "lab end sm");'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): don't guess latency; know these five numbers.", body='''
          var rows = [["MEMORY", 1060], ["SSD READ", 1130], ["DATA CENTER TRIP", 1200], ["DISK SEEK", 1270], ["ACROSS THE OCEAN", 1340]];
          var card = K.card(svg, 540, 1200, 760, 400, null, { lit: true });
          var qs = el("g", {}, svg);
          rows.forEach(function (r) {
            K.txt(svg, 200, r[1] + 12, r[0], "lab-fg");
            K.txt(qs, 860, r[1] + 12, "? ? ?", "lab end");
          });
          var five = G.pill(svg, 540, 1460, "KNOW THESE 5 NUMBERS", { align: "mid", size: 30, h: 54 });
          K.punch(tl, qs, C.guess - 0.05, 1.04);
          K.punch(tl, five, C.five - 0.05, 1.06);
''')
FR["02-memory"] = dict(note="First, memory. One read from main memory takes about a hundred nanoseconds.", body='''
          var r = LT.ram(svg, 540, 1090);
          K.txt(svg, 540, 1190, "MAIN MEMORY (RAM)", "lab-fg mid");
          K.pop(tl, r, C.memory - 0.2);
          var n = K.txt(svg, 540, 1290, "≈ 100 ns", "k-num");
          K.popIn(tl, n, C.hundred - 0.12);
          var ru = LT.ruler(svg, 1380);
          var m = ru.mark(100);
          K.pop(tl, m, C.nanoseconds - 0.15);
          ''' + APPROX)
FR["03-ssd"] = dict(note="An SSD random read takes about a hundred microseconds. That's roughly a thousand times slower.", body='''
          var s = LT.ssd(svg, 540, 1080);
          K.txt(svg, 540, 1190, "SSD · RANDOM READ", "lab-fg mid");
          K.pop(tl, s, C.ssd - 0.2);
          var n = K.txt(svg, 540, 1290, "≈ 100 µs", "k-num");
          K.popIn(tl, n, C.hundred - 0.12);
          var ru = LT.ruler(svg, 1380);
          ru.mark(100, "lt-mark-d");
          var m = ru.mark(1e5);
          K.pop(tl, m, C.microseconds - 0.15);
          var br = el("g", {}, svg);
          var a = LT.xAt(100), b = LT.xAt(1e5);
          el("path", { d: "M" + a + " 1322V1310H" + b + "V1322", class: "ln-fg" }, br);
          K.fade(tl, n, C.thousand - 0.3, 1, 0, 0.25);
          var big = K.txt(svg, 540, 1290, "≈ 1,000× SLOWER", "k-num");
          K.popIn(tl, big, C.thousand - 0.1);
          K.pop(tl, br, C.thousand - 0.15);
          ''' + APPROX)
FR["04-datacenter"] = dict(note="A network round trip inside one data center is about half a millisecond.", body='''
          var a = K.server(svg, 330, 1040, 90, null);
          var b = K.server(svg, 750, 1040, 90, null);
          var go = K.arrow(svg, [420, 1060], [660, 1060]);
          var back = K.arrow(svg, [660, 1110], [420, 1110]);
          K.txt(svg, 540, 1200, "ONE DATA CENTER · THERE AND BACK", "lab-fg mid");
          K.drawArrow(tl, go, C.round - 0.2, 0.35);
          K.drawArrow(tl, back, C.trip - 0.1, 0.35);
          var n = K.txt(svg, 540, 1290, "≈ 0.5 ms", "k-num");
          K.popIn(tl, n, C.half - 0.12);
          var ru = LT.ruler(svg, 1380);
          ru.mark(100, "lt-mark-d");
          ru.mark(1e5, "lt-mark-d");
          var m = ru.mark(5e5);
          K.pop(tl, m, C.millisecond - 0.15);
          ''' + APPROX)
FR["05-disk"] = dict(note="A spinning disk seek is around ten milliseconds, so random reads there hurt.", body='''
          var d = LT.disk(svg, 470, 1070);
          K.txt(svg, 540, 1210, "SPINNING DISK · SEEK", "lab-fg mid");
          K.pop(tl, d, C.disk - 0.2);
          tl.fromTo(d.arm, { rotation: 0, svgOrigin: "620 1150" }, { rotation: -14, svgOrigin: "620 1150", duration: 0.6, ease: "power2.inOut", immediateRender: false }, K.at(C.seek - 0.1));
          var n = K.txt(svg, 540, 1300, "≈ 10 ms", "k-num");
          K.popIn(tl, n, C.ten - 0.12);
          var ru = LT.ruler(svg, 1390);
          ru.mark(100, "lt-mark-d");
          ru.mark(1e5, "lt-mark-d");
          ru.mark(5e5, "lt-mark-d");
          var m = ru.mark(1e7);
          K.pop(tl, m, C.milliseconds - 0.15);
          ''' + APPROX)
FR["06-ocean"] = dict(note="And a packet from California to Europe and back takes about a hundred and fifty milliseconds.", body='''
          var g = el("g", {}, svg);
          el("circle", { cx: 220, cy: 1130, r: 12, class: "fg" }, g);
          el("circle", { cx: 860, cy: 1130, r: 12, class: "fg" }, g);
          K.txt(g, 220, 1180, "CALIFORNIA", "lab-fg mid sm");
          K.txt(g, 860, 1180, "EUROPE", "lab-fg mid sm");
          var waves = el("path", { d: "M420 1150q20 -14 40 0t40 0t40 0t40 0t40 0t40 0", class: "ln" }, g);
          var arc = el("path", { d: "M220 1110Q540 900 860 1110", class: "ln-fg" }, svg);
          var arc2 = el("path", { d: "M860 1110Q540 1000 220 1110", class: "dash" }, svg);
          K.pop(tl, g, C.california - 0.25);
          G.draw(tl, arc, K.at(C.europe - 0.2), 0.5);
          G.draw(tl, arc2, K.at(C.back - 0.1), 0.5);
          var n = K.txt(svg, 540, 1290, "≈ 150 ms", "k-num");
          K.popIn(tl, n, C.fifty - 0.12);
          var ru = LT.ruler(svg, 1380);
          [100, 1e5, 5e5, 1e7].forEach(function (v) { ru.mark(v, "lt-mark-d"); });
          var m = ru.mark(1.5e8);
          K.pop(tl, m, C.milliseconds - 0.15);
          ''' + APPROX)

CSS = '''
.lt-chip { fill: #1c1c1b; stroke: #8c8c8a; stroke-width: 2; }
.lt-arm { stroke: #f2f2f0; stroke-width: 6; stroke-linecap: round; fill: none; }
.lt-mark { stroke: #f2f2f0; stroke-width: 4; stroke-linecap: round; fill: none; }
.lt-mark-d { stroke: #5e5e5c; stroke-width: 3; stroke-linecap: round; fill: none; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"guess": "guess", "latency": "latency", "interview": "interview", "five": "five",
                                  "numbers": "numbers"}, {}),
    ("f02-memory", "02-memory.html", {"memory": "memory", "main": "main", "hundred": "hundred",
                                      "nanoseconds": "nanoseconds"}, {}),
    ("f03-ssd", "03-ssd.html", {"ssd": "ssd", "hundred": "hundred", "microseconds": "microseconds",
                                "thousand": "thousand", "slower": "slower"}, {}),
    ("f04-datacenter", "04-datacenter.html", {"round": "round", "trip": "trip", "data": "data", "half": "half",
                                              "millisecond": "millisecond"}, {}),
    ("f05-disk", "05-disk.html", {"disk": "disk", "seek": "seek", "ten": "ten", "milliseconds": "milliseconds",
                                  "hurt": "hurt"}, {}),
    ("f06-ocean", "06-ocean.html", {"california": "california", "europe": "europe", "back": "back",
                                    "fifty": "fifty", "milliseconds": "milliseconds"}, {}),
    ("f07-recap", "07-recap.html", {"memory": "memory", "ssd": "ssd", "data": "data", "disk": "disk",
                                    "ocean": "ocean", "close": "close"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n43": "forty-three"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"guess", "latency", "five", "numbers"},
    {"memory", "hundred", "nanoseconds"},
    {"ssd", "hundred", "microseconds", "thousand", "slower"},
    {"round", "trip", "data", "center", "half", "millisecond"},
    {"disk", "seek", "ten", "milliseconds", "hurt"},
    {"california", "europe", "hundred", "fifty", "milliseconds"},
    {"memory", "ssd", "data", "center", "disk", "ocean", "close"},
    {"save", "follow", "part", "forty-three"},
]

EPISODE = "42"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["RAM", "SSD", "DC", "DISK", "OCEAN"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["MAIN MEMORY", "SSD READ", "DATA CENTER TRIP", "DISK SEEK", "ACROSS THE OCEAN"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("memory", 0), ("ssd", 1), ("data", 2), ("disk", 3), ("ocean", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["MEMORY · 100 ns", "SSD · 100 µs", "DATA CENTER · 0.5 ms", "DISK SEEK · 10 ms", "OCEAN · 150 ms"],
            ["memory", "ssd", "data", "disk", "ocean"], "KEEP HOT DATA CLOSE", "close")
tighten_recap(EPS, EP)
write_close(EP, 43, "forty-three")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS + CSS)
print("ep42 templates written")
