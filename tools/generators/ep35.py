import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS, tighten_recap

EP = "sd35-estimation"

SCENE = KIT + r'''// Episode 35's picture: back-of-the-envelope maths as cards of monospace lines. The numbers are a stated scenario
// (10M daily users, 2 posts a day, 1 KB a post, 5 years); a day is rounded to 100,000 seconds.
var ES = (function () {
  var el = G.el;
  // a maths line: dim working on the left, the result in white on the right
  function line(parent, y, work, result) {
    var g = el("g", {}, parent);
    K.txt(g, 170, y, work, "k-code-d");
    if (result) K.txt(g, 910, y, result, "k-code end");
    return g;
  }
  return { line: line };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): nobody wants your exact number; they want your method.", body='''
          var ex = K.card(svg, 325, 1170, 380, 220, null, { dash: true });
          K.txt(ex, 325, 1150, "231.48 / s", "k-code-d mid", 40);
          K.txt(ex, 325, 1220, "EXACT NUMBER", "lab mid sm");
          K.cross(ex, 490, 1080, 20);
          var me = K.card(svg, 755, 1170, 380, 220, null, { lit: true });
          K.txt(me, 755, 1150, "≈ 200 / s", "k-code mid", 40);
          K.txt(me, 755, 1220, "THE METHOD", "lab-fg mid sm");
          K.check(me, 920, 1080, 20);
          var how = G.pill(svg, 540, 1450, "SHOW HOW YOU GOT THERE", { align: "mid", size: 30, h: 54 });
          K.punch(tl, ex, C.exact - 0.05, 1.04);
          K.punch(tl, me, C.method - 0.05, 1.05);
''')
FR["02-assume"] = dict(note="First, say your assumptions out loud: ten million daily users, each posting twice a day.", body='''
          var pad = K.card(svg, 540, 1230, 760, 380, null, { lit: true });
          K.txt(svg, 540, 1100, "ASSUMPTIONS, SAID OUT LOUD", "lab-fg mid");
          var crowd = el("g", {}, svg);
          [0, 1, 2, 3, 4].forEach(function (k) { K.person(crowd, 230 + k * 62, 1210, 0.5); });
          K.txt(crowd, 560, 1225, "10M USERS A DAY", "mono-fg");
          K.pop(tl, crowd, C.million - 0.2);
          var posts = el("g", {}, svg);
          K.page(posts, 260, 1330, { w: 60, h: 76, lit: true });
          K.page(posts, 340, 1330, { w: 60, h: 76, lit: true });
          K.txt(posts, 560, 1345, "× 2 POSTS EACH", "mono-fg");
          K.pop(tl, posts, C.twice - 0.15);
''')
FR["03-divide"] = dict(note="Next, per second: a day is about a hundred thousand seconds, so two hundred posts a second.", body='''
          var s = K.card(svg, 540, 1220, 800, 360, null, { lit: true });
          K.txt(svg, 540, 1090, "PER SECOND", "lab-fg mid");
          var a = ES.line(svg, 1170, "20M posts a day", null);
          var b = ES.line(svg, 1240, "÷ 100,000 s in a day", null);
          var r = ES.line(svg, 1320, " ", "≈ 200 posts / s");
          K.txt(svg, 540, 1450, "(86,400 s, ROUNDED UP)", "lab mid sm");
          K.pop(tl, b, C.hundred - 0.2);
          K.popIn(tl, r, C.two - 0.12);
''')
FR["04-peak"] = dict(note="Traffic isn't flat, so plan for double at peak: four hundred a second.", body='''
          var g = el("g", {}, svg);
          // a day of traffic: the curve tops out (flat tangent) at (740, 1160), twice as high above 1400 as the average
          var d = "M140 1330C220 1330 260 1300 330 1290S440 1320 520 1280S660 1160 740 1160S860 1290 940 1300";
          var wave = el("path", { d: d, class: "ln-fg" }, g);
          G.draw(tl, wave, K.at(C.traffic - 0.1), 0.8);
          var avg = el("path", { d: "M140 1280H940", class: "dash" }, svg);
          K.reveal(tl, avg, C.flat - 0.1);
          K.reveal(tl, K.txt(svg, 150, 1262, "AVERAGE 200/s", "lab sm"), C.flat);
          var pk = el("g", {}, svg);
          el("path", { d: "M600 1160H900", class: "dash" }, pk);
          el("circle", { cx: 740, cy: 1160, r: 10, class: "fg" }, pk);
          K.txt(pk, 740, 1125, "PEAK ≈ 2× AVERAGE", "lab-fg mid");
          K.pop(tl, pk, C.peak - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1450, "PLAN FOR 400 / s", { align: "mid", size: 30, h: 54 }), C.four - 0.12);
''')
FR["05-store"] = dict(note="Storage: at one kilobyte a post, that's twenty gigabytes a day, about thirty-six terabytes in five years.", body='''
          K.card(svg, 540, 1220, 800, 360, null, { lit: true });
          K.txt(svg, 540, 1090, "STORAGE", "lab-fg mid");
          var a = ES.line(svg, 1170, "1 KB × 20M posts", null);
          var b = ES.line(svg, 1240, " ", "= 20 GB a day");
          var c = ES.line(svg, 1320, "× 365 × 5 years", "≈ 36 TB");
          K.pop(tl, a, C.kilobyte - 0.15);
          K.pop(tl, b, C.gigabytes - 0.15);
          K.popIn(tl, c, C.terabytes - 0.15);
''')
FR["06-decide"] = dict(note="Last, decide: one database takes those writes, but that much data means planning to shard.", body='''
          var one = el("g", {}, svg);
          K.db(one, 300, 1110, 90, 110, null, true);
          K.txt(one, 300, 1310, "400 WRITES/s", "lab-fg mid");
          K.check(one, 400, 1095, 20);
          K.pop(tl, one, C.database - 0.15);
          var sh = el("g", {}, svg);
          [670, 790, 910].forEach(function (x) { K.db(sh, x, 1130, 48, 80, null, false); });
          K.txt(sh, 790, 1310, "36 TB → SHARDS", "lab-fg mid");
          K.pop(tl, sh, C.data - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1440, "PLAN TO SHARD", { align: "mid", size: 30, h: 54 }), C.shard - 0.15);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"nobody": "nobody", "interview": "interview", "exact": "exact", "number": "number",
                                  "method": "method"}, {}),
    ("f02-assume", "02-assume.html", {"firstw": "first", "assumptions": "assumptions", "ten": "ten",
                                      "million": "million", "users": "users", "twice": "twice"}, {}),
    ("f03-divide", "03-divide.html", {"nextw": "next", "second": "second", "day": "day", "hundred": "hundred",
                                      "thousand": "thousand", "two": "two", "posts": "posts"}, {}),
    ("f04-peak", "04-peak.html", {"traffic": "traffic", "flat": "flat", "double": "double", "peak": "peak",
                                  "four": "four"}, {}),
    ("f05-store", "05-store.html", {"storage": "storage", "kilobyte": "kilobyte", "gigabytes": "gigabytes",
                                    "terabytes": "terabytes", "years": "years"}, {}),
    ("f06-decide", "06-decide.html", {"lastw": "last", "decide": "decide", "database": "database", "writes": "writes",
                                      "data": "data", "shard": "shard"}, {}),
    ("f07-recap", "07-recap.html", {"assume": "assume", "divide": "divide", "double": "double", "store": "store",
                                    "decide": "decide", "show": "show"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n36": "thirty-six"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"nobody", "exact", "number", "method"},
    {"assumptions", "ten", "million", "users", "twice"},
    {"second", "hundred", "thousand", "two", "posts"},
    {"flat", "double", "peak", "four"},
    {"kilobyte", "gigabytes", "thirty-six", "terabytes"},
    {"decide", "database", "writes", "shard"},
    {"assume", "divide", "double", "store", "decide", "method"},
    {"save", "follow", "part", "thirty-six"},
]

EPISODE = "35"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["ASSUME", "DIVIDE", "PEAK", "STORE", "DECIDE"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["ASSUMPTIONS", "PER SECOND", "PEAK", "STORAGE", "WHAT IT MEANS"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("assume", 0), ("divide", 1), ("double", 2), ("store", 3), ("decide", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["ASSUME", "DIVIDE", "DOUBLE", "STORE", "DECIDE"], ["assume", "divide", "double", "store", "decide"],
            "SHOW THE METHOD", "show")
tighten_recap(EPS, EP)
write_close(EP, 36, "thirty-six")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep35 templates written")
