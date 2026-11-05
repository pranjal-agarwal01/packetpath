import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd31-unique-ids"

SCENE = KIT + r'''// Episode 31's picture: a 64-bit ID drawn as 64 cells (Twitter's Snowflake layout: 1 unused sign bit,
// 41 bits of milliseconds, 10 bits of machine, 12 bits of sequence). Lit cells are the part being talked about.
var SF = (function () {
  var el = G.el, X0 = 124, CW = 13;
  function bar(parent, y) {
    var g = el("g", {}, parent);
    for (var i = 0; i < 64; i++) el("rect", { x: X0 + i * CW, y: y - 24, width: CW - 3, height: 48, rx: 2, class: "sf-c" }, g);
    return g;
  }
  // a lit copy of cells [a, b)
  function span(parent, y, a, b, cls) {
    var g = el("g", {}, parent);
    for (var i = a; i < b; i++) el("rect", { x: X0 + i * CW, y: y - 24, width: CW - 3, height: 48, rx: 2, class: cls || "sf-on" }, g);
    return g;
  }
  function mid(a, b) { return X0 + (a * CW + b * CW - 3) / 2; }
  // a bracket under (or over) cells [a, b), with its label
  function brace(parent, y, a, b, text, up) {
    var g = el("g", {}, parent), x0 = X0 + a * CW, x1 = X0 + b * CW - 3, s = up ? -1 : 1;
    el("path", { d: "M" + x0 + " " + y + "V" + (y + 14 * s) + "H" + x1 + "V" + y, class: "ln-fg" }, g);
    K.txt(g, (x0 + x1) / 2, up ? y - 32 : y + 54, text, "lab-fg mid");
    return g;
  }
  function verdict(parent, y, text, good) {
    var g = el("g", {}, parent);
    if (good) K.check(g, 250, y - 10, 20); else K.cross(g, 250, y - 10, 20);
    K.txt(g, 290, y, text, "lab-fg");
    return g;
  }
  return { X0: X0, CW: CW, bar: bar, span: span, mid: mid, brace: brace, verdict: verdict };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): your tweet's ID never came from a central counter; it is 64 bits.", body='''
          K.txt(svg, 540, 1060, "YOUR TWEET'S ID", "lab-fg mid");
          var b = SF.bar(svg, 1150);
          var n64 = K.txt(svg, 540, 1270, "64 BITS", "k-num");
          var cc = el("g", {}, svg);
          K.card(cc, 540, 1400, 440, 80, "CENTRAL COUNTER", { dash: true });
          K.cross(cc, 760, 1360, 20);
          K.punch(tl, cc, C.counter - 0.05, 1.05);
          K.punch(tl, b, C.sixtyfour - 0.05, 1.03);
          K.punch(tl, n64, C.bits - 0.05, 1.08);
''')
FR["02-counter"] = dict(note="One database counting up is simple, until every server is waiting on it.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg);
          K.db(top, 540, 1060, 80, 90, null, true);
          K.txt(top, 650, 1112, "1, 2, 3 ...", "k-code");
          var simple = G.pill(svg, 300, 1095, "SIMPLE", { align: "mid", size: 26, h: 46, outline: true });
          K.pop(tl, simple, C.simple - 0.15);
          var arrows = [[250, 500], [540, 540], [830, 580]].map(function (p) {
            return K.arrow(lines, [p[0], 1326], [p[1], 1196], "ln");
          });
          [250, 540, 830].forEach(function (x) { K.server(top, x, 1380, 62, null); });
          arrows.forEach(function (a, k) { K.drawArrow(tl, a, C.every - 0.2 + k * 0.08, 0.35); });
          var wait = el("g", {}, svg);
          [250, 540, 830].forEach(function (x) { G.pill(wait, x, 1466, "WAITING", { align: "mid", size: 22, h: 38, outline: true }); });
          K.pop(tl, wait, C.waiting - 0.15);
''')
FR["03-uuid"] = dict(note="Random UUIDs need no coordination, but they're long, and they don't sort by time.", body='''
          K.sheet(svg, 140, 1030, 800, [{ t: "f47ac10b-58cc-4372-a567-0e02b2c3d479" }]);
          K.txt(svg, 540, 1180, "RANDOM UUID · 128 BITS", "lab mid");
          K.pop(tl, SF.verdict(svg, 1270, "NO COORDINATION", true), C.coordination - 0.15);
          K.pop(tl, SF.verdict(svg, 1350, "LONG: 36 CHARACTERS", false), C.long - 0.15);
          K.pop(tl, SF.verdict(svg, 1430, "NO TIME ORDER", false), C.time - 0.15);
''')
FR["04-time"] = dict(note="Twitter's Snowflake fits an ID in 64 bits; 41 of them hold the time, in milliseconds.", body='''
          K.txt(svg, 540, 1060, "SNOWFLAKE ID · 64 BITS", "lab-fg mid");
          var b = SF.bar(svg, 1180);
          K.txt(svg, SF.X0, 1138, "SIGN, UNUSED", "lab sm");
          var t = SF.span(svg, 1180, 1, 42);
          var br = SF.brace(svg, 1216, 1, 42, "TIME · 41 BITS");
          var ms = K.txt(svg, SF.mid(1, 42), 1330, "MILLISECONDS SINCE A FIXED START", "lab mid sm");
          K.punch(tl, b, C.sixtyfour - 0.05, 1.03);
          K.reveal(tl, t, C.fortyone - 0.1);
          K.pop(tl, br, C.time - 0.15);
          K.pop(tl, ms, C.milliseconds - 0.15);
''')
FR["05-machine"] = dict(note="Ten bits name the machine, and twelve count up within the same millisecond.", body='''
          K.txt(svg, 540, 1060, "SNOWFLAKE ID · 64 BITS", "lab-fg mid");
          SF.bar(svg, 1230);
          SF.span(svg, 1230, 1, 42, "sf-mid");
          K.txt(svg, SF.mid(1, 42), 1320, "TIME · 41", "lab mid");
          var m = SF.span(svg, 1230, 42, 52), mb = SF.brace(svg, 1266, 42, 52, "MACHINE · 10");
          var s = SF.span(svg, 1230, 52, 64), sb = SF.brace(svg, 1194, 52, 64, "COUNTER · 12", true);
          K.reveal(tl, m, C.ten - 0.1);
          K.pop(tl, mb, C.machine - 0.15);
          K.reveal(tl, s, C.twelve - 0.1);
          K.pop(tl, sb, C.twelve);
          K.pop(tl, G.pill(svg, 540, 1440, "RESETS EVERY MILLISECOND", { align: "mid", size: 26, h: 46, outline: true }), C.millisecond - 0.15);
''')
FR["06-rate"] = dict(note="So each machine can make 4,096 IDs per millisecond, roughly in time order.", body='''
          var big = K.txt(svg, 540, 1170, "4,096", "k-big");
          var sub = K.txt(svg, 540, 1240, "IDs PER MILLISECOND, PER MACHINE", "lab-fg mid");
          var why = K.txt(svg, 540, 1310, "12 BITS = 4,096 VALUES", "k-code-d mid", 28);
          K.popIn(tl, big, C.four - 0.1);
          K.pop(tl, sub, C.millisecond - 0.2);
          K.pop(tl, why, C.millisecond + 0.2);
          K.pop(tl, G.pill(svg, 540, 1440, "ROUGHLY IN TIME ORDER", { align: "mid", size: 30, h: 54 }), C.order - 0.2);
''')

CSS = '''
.sf-c { fill: #161615; stroke: #3c3c3a; stroke-width: 1.2; }
.sf-on { fill: #f2f2f0; }
.sf-mid { fill: #6e6e6c; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"id": "id", "never": "never", "central": "central", "counter": "counter",
                                  "sixtyfour": "sixty-four", "bits": "bits"}, {}),
    ("f02-counter", "02-counter.html", {"database": "database", "counting": "counting", "simple": "simple",
                                        "every": "every", "server": "server", "waiting": "waiting"}, {}),
    ("f03-uuid", "03-uuid.html", {"random": "random", "uuids": "uuids", "coordination": "coordination",
                                  "long": "long", "sort": "sort", "time": "time"}, {}),
    ("f04-time", "04-time.html", {"snowflake": "snowflake", "sixtyfour": "sixty-four", "fortyone": "forty-one",
                                  "time": "time", "milliseconds": "milliseconds"}, {}),
    ("f05-machine", "05-machine.html", {"ten": "ten", "machine": "machine", "twelve": "twelve", "count": "count",
                                        "millisecond": "millisecond"}, {}),
    ("f06-rate", "06-rate.html", {"machine": "machine", "four": "four", "ninetysix": "ninety-six", "ids": "ids",
                                  "millisecond": "millisecond", "roughly": "roughly", "order": "order"}, {}),
    ("f07-recap", "07-recap.html", {"time": "time", "machine": "machine", "counter": "counter", "unique": "unique",
                                    "ask": "ask"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n32": "thirty-two"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"id", "central", "counter", "sixty-four", "bits"},
    {"database", "simple", "waiting"},
    {"uuids", "coordination", "long", "time"},
    {"snowflake", "sixty-four", "forty-one", "time", "milliseconds"},
    {"ten", "machine", "twelve", "millisecond"},
    {"four", "thousand", "ninety-six", "millisecond", "order"},
    {"time", "machine", "counter", "unique", "ask"},
    {"save", "follow", "part", "thirty-two"},
]

EPISODE = "31"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["DB", "UUID", "TIME", "NODE", "RATE"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["ONE COUNTER", "RANDOM UUIDS", "41 BITS OF TIME", "MACHINE + COUNTER", "4,096 PER MS"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("time", 2), ("machine", 3), ("counter", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["TIME", "MACHINE", "COUNTER"], ["time", "machine", "counter"], "NO SERVER ASKS ANOTHER", "ask")
write_close(EP, 32, "thirty-two")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS + CSS)
print("ep31 templates written")
