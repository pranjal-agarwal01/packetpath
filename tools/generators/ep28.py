import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd28-requirements"

SCENE = KIT + r'''// Episode 28's picture: two lists side by side. FUNCTIONAL (what the system does) and NON-FUNCTIONAL (how well),
// then what each one shapes, the choices they force, and a number on every "how well".
var RQ = (function () {
  var el = G.el;
  // a list card: title row, then rows revealed by the caller
  function list(parent, cx, cy, w, h, title) {
    var g = K.card(parent, cx, cy, w, h, null, { lit: true });
    K.txt(g, cx, cy - h / 2 + 56, title, "lab-fg mid");
    el("path", { d: "M" + (cx - w / 2 + 30) + " " + (cy - h / 2 + 84) + "H" + (cx + w / 2 - 30), class: "ln-dim" }, g);
    return g;
  }
  function row(parent, x, y, text) {
    var g = el("g", {}, parent);
    el("circle", { cx: x, cy: y - 10, r: 7, class: "fg" }, g);
    K.txt(g, x + 30, y, text, "mono-fg");
    return g;
  }
  return { list: list, row: row };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): two kinds of requirements, and most people stop at the first.", body='''
          var f = K.card(svg, 325, 1170, 380, 210, null, { lit: true });
          K.txt(f, 325, 1160, "FUNCTIONAL", "lab-fg mid");
          K.txt(f, 325, 1210, "WHAT IT DOES", "lab mid sm");
          K.check(f, 490, 1090, 18);
          var n = K.card(svg, 755, 1170, 380, 210, null, { dash: true });
          K.txt(n, 755, 1160, "NON-FUNCTIONAL", "lab-fg mid");
          K.txt(n, 755, 1210, "HOW WELL", "lab mid sm");
          K.qmark(n, 920, 1090, 20);
          var stop = G.pill(svg, 540, 1450, "DON'T STOP AT THE FIRST", { align: "mid", size: 30, h: 54 });
          K.punch(tl, f, C.two - 0.05, 1.04);
          K.punch(tl, n, C.kinds - 0.05, 1.04);
          K.punch(tl, stop, C.stop - 0.05, 1.06);
''')
FR["02-what"] = dict(note="Functional requirements say what the system does: post a photo, follow a friend, see a feed.", body='''
          RQ.list(svg, 540, 1215, 640, 380, "FUNCTIONAL · WHAT IT DOES");
          [[C.photo, "POST A PHOTO"], [C.friend, "FOLLOW A FRIEND"], [C.feed, "SEE A FEED"]].forEach(function (r, k) {
            K.pop(tl, RQ.row(svg, 300, 1180 + k * 78, r[1]), r[0] - 0.15);
          });
''')
FR["03-how"] = dict(note="Non-functional ones say how well it does it: how fast, how available, how big it can grow.", body='''
          RQ.list(svg, 540, 1215, 640, 380, "NON-FUNCTIONAL · HOW WELL");
          [[C.fast, "FAST", 0.8], [C.available, "AVAILABLE", 0.95], [C.grow, "GROWS", 0.6]].forEach(function (r, k) {
            var g = el("g", {}, svg), y = 1180 + k * 78;
            K.txt(g, 280, y, r[1], "mono-fg");
            K.meter(g, 560, y - 10, 240, r[2]);
            K.pop(tl, g, r[0] - 0.15);
          });
''')
FR["04-shape"] = dict(note="Functional ones shape your APIs and data; non-functional ones shape the architecture.", body='''
          K.txt(svg, 300, 1060, "FUNCTIONAL", "lab-fg mid");
          K.txt(svg, 780, 1060, "NON-FUNCTIONAL", "lab-fg mid");
          var a1 = K.arrow(svg, [300, 1085], [300, 1135]), a2 = K.arrow(svg, [780, 1085], [780, 1135]);
          var api = el("g", {}, svg);
          K.card(api, 300, 1260, 380, 220, null, { lit: true });
          K.txt(api, 300, 1210, "APIs + DATA", "lab-fg mid");
          K.txt(api, 300, 1268, "POST /photos", "k-code mid");
          K.db(api, 300, 1308, 44, 40, null, false);
          var arch = el("g", {}, svg);
          K.card(arch, 780, 1260, 380, 220, null, { lit: true });
          K.txt(arch, 780, 1210, "ARCHITECTURE", "lab-fg mid");
          [690, 780, 870].forEach(function (x) { K.server(arch, x, 1300, 44, null); });
          K.drawArrow(tl, a1, C.apis - 0.35, 0.3);
          K.pop(tl, api, C.apis - 0.1);
          K.drawArrow(tl, a2, C.architecture - 0.35, 0.3);
          K.pop(tl, arch, C.architecture - 0.1);
''')
FR["05-choices"] = dict(note="The feed must load fast? Add a cache. It can't go down? Add replicas.", body='''
          var q1 = G.pill(svg, 330, 1110, "FEED MUST BE FAST?", { align: "mid", size: 26, h: 48, outline: true });
          var a1 = el("g", {}, svg);
          K.db(a1, 720, 1078, 46, 46, null, true);
          K.txt(a1, 860, 1120, "+ CACHE", "mono-fg mid");
          var q2 = G.pill(svg, 330, 1320, "CAN'T GO DOWN?", { align: "mid", size: 26, h: 48, outline: true });
          var a2 = el("g", {}, svg);
          [650, 740, 830].forEach(function (x, k) { K.db(a2, x, 1288, 34, 40, null, k === 0); });
          K.txt(a2, 740, 1405, "+ REPLICAS", "mono-fg mid");
          K.pop(tl, q1, C.feed - 0.15);
          K.pop(tl, a1, C.cache - 0.15);
          K.pop(tl, q2, C.down - 0.25);
          K.pop(tl, a2, C.replicas - 0.15);
''')
FR["06-number"] = dict(note="Put a number on each, like the feed loads in under a second. You can't design for 'fast'.", body='''
          var num = el("g", {}, svg);
          K.card(num, 540, 1150, 520, 200, null, { lit: true });
          K.txt(num, 540, 1105, "FEED LOAD TIME", "lab mid");
          K.txt(num, 540, 1195, "< 1 SECOND", "k-num");
          K.popIn(tl, num, C.number - 0.15);
          var vague = K.txt(svg, 540, 1390, "\\"FAST\\"", "k-num-d");
          K.reveal(tl, vague, C.design - 0.2);
          K.strike(tl, svg, 430, 650, 1372, C.fast - 0.1);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"design": "design", "two": "two", "kinds": "kinds", "requirements": "requirements",
                                  "stop": "stop", "firstw": "first"}, {}),
    ("f02-what", "02-what.html", {"functional": "functional", "what": "what", "does": "does", "photo": "photo",
                                  "friend": "friend", "feed": "feed"}, {}),
    ("f03-how", "03-how.html", {"nonf": "non-functional", "well": "well", "fast": "fast", "available": "available",
                                "grow": "grow"}, {}),
    ("f04-shape", "04-shape.html", {"functional": "functional", "shape": "shape", "apis": "apis", "data": "data",
                                    "nonf": "non-functional", "shape2": "shape", "architecture": "architecture"}, {}),
    ("f05-choices", "05-choices.html", {"feed": "feed", "fast": "fast", "cache": "cache", "down": "down",
                                        "replicas": "replicas"}, {}),
    ("f06-number", "06-number.html", {"number": "number", "each": "each", "feed": "feed", "second": "second",
                                      "design": "design", "fast": "fast"}, {}),
    ("f07-recap", "07-recap.html", {"what": "what", "how": "how", "both": "both", "drawing": "drawing"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n29": "twenty-nine"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"two", "kinds", "requirements", "stop", "first"},
    {"functional", "what", "photo", "friend", "feed"},
    {"non-functional", "well", "fast", "available", "grow"},
    {"apis", "data", "architecture"},
    {"fast", "cache", "down", "replicas"},
    {"number", "second", "fast"},
    {"what", "how", "well", "both", "lists"},
    {"save", "follow", "part", "twenty-nine"},
]

EPISODE = "28"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["WHAT", "HOW", "SHAPE", "PICK", "NUMBER"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["FUNCTIONAL", "NON-FUNCTIONAL", "WHAT THEY SHAPE", "NEEDS → CHOICES", "PUT A NUMBER ON IT"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("what", 0), ("how", 1)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["WHAT IT DOES", "HOW WELL"], ["what", "how"], "WRITE BOTH LISTS FIRST", "both")
write_close(EP, 29, "twenty-nine")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep28 templates written")
