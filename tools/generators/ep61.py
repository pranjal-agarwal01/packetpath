import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd61-cache-stampede"

# The cache stampede pattern (no numbers): a hot key expires, concurrent misses all rebuild it at once.
SCENE = KIT + r'''// Episode 61's pictures: a crowd of request dots, a cache card holding one hot key, and the database.
var ST = (function () {
  var el = G.el;
  // a column block of request dots from (x0, y0); g.dots holds them
  function crowd(parent, x0, y0, cols, rows, gap) {
    var g = el("g", {}, parent), out = [];
    for (var r = 0; r < rows; r++) for (var c = 0; c < cols; c++) {
      out.push(el("circle", { cx: x0 + c * gap, cy: y0 + r * gap, r: 9, class: "fg" }, g));
    }
    g.dots = out;
    return g;
  }
  // the cache card with a key row; g.row is the key text
  function cache(parent, cx, cy, text) {
    var g = el("g", {}, parent);
    K.card(g, cx, cy, 260, 150, null, { lit: true });
    K.txt(g, cx, cy - 30, "CACHE", "lab-fg mid");
    g.row = K.txt(g, cx, cy + 30, text, "k-code mid");
    return g;
  }
  return { crowd: crowd, cache: cache };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): never let a hot cache key expire on its own; your database pays.", body='''
          var cr = ST.crowd(svg, 130, 1080, 3, 5, 44);
          var ca = el("g", {}, svg);
          K.card(ca, 470, 1170, 220, 130, null, { dash: true });
          K.txt(ca, 470, 1150, "CACHE", "lab mid");
          K.txt(ca, 470, 1200, "EXPIRED", "k-code-d mid");
          var arrows = el("g", {}, svg);
          [1100, 1170, 1240].forEach(function (y) { K.arrow(arrows, [590, y], [740, 1170]); });
          var d = K.db(svg, 850, 1110, 80, 110, "DATABASE", true);
          K.txt(svg, 540, 1440, "EVERYONE AT ONCE", "lab-fg mid");
          K.punch(tl, ca, C.expire - 0.05, 1.05);
          K.punch(tl, d, C.database - 0.05, 1.06);
''')
FR["02-hot"] = dict(note="A popular item sits in the cache, so the database barely sees its traffic.", body='''
          var cr = ST.crowd(svg, 130, 1080, 3, 5, 44);
          var ca = ST.cache(svg, 500, 1170, "trending:1");
          K.pop(tl, ca, C.cache - 0.2);
          var a = K.arrow(svg, [250, 1170], [365, 1170]);
          K.drawArrow(tl, a, C.popular - 0.1);
          var d = K.db(svg, 860, 1110, 70, 100, "DATABASE");
          K.fade(tl, d, C.database - 0.1, 1, 0.35, 0.4);
          K.pop(tl, K.txt(svg, 860, 1330, "BARELY TOUCHED", "lab mid sm"), C.barely - 0.15);
          K.pop(tl, G.pill(svg, 500, 1440, "HIT, HIT, HIT", { align: "mid", size: 28, h: 50 }), C.popular + 0.4);
''')
FR["03-expire"] = dict(note="Then its timer runs out, and every request in that moment misses the cache.", body='''
          var cr = ST.crowd(svg, 130, 1080, 3, 5, 44);
          var ca = ST.cache(svg, 500, 1170, "trending:1");
          var t = el("g", {}, svg);
          el("circle", { cx: 500, cy: 1360, r: 44, class: "ring" }, t);
          K.seg(t, [500, 1360], [500, 1330], "ln-fg");
          K.seg(t, [500, 1360], [524, 1360], "ln-fg");
          K.pop(tl, t, C.timer - 0.2);
          K.fade(tl, ca.row, C.runs - 0.05, 1, 0.1, 0.3);
          var miss = el("g", {}, svg);
          K.cross(miss, 760, 1170, 30);
          K.txt(miss, 760, 1250, "MISS", "lab-fg mid");
          K.popIn(tl, miss, C.misses - 0.1);
          cr.dots.forEach(function (dt, i) { K.fade(tl, dt, C.every - 0.1 + i * 0.03, 0.4, 1, 0.2); });
''')
FR["04-stampede"] = dict(note="They all go to the database to rebuild the same value at once. That's a stampede.", body='''
          var cr = ST.crowd(svg, 130, 1050, 3, 7, 44);
          var lines = el("g", {}, svg);
          for (var i = 0; i < 7; i++) K.arrow(lines, [250, 1050 + i * 44], [690, 1200], "ln");
          K.reveal(tl, lines, C.database - 0.3, 0.4);
          var d = K.db(svg, 820, 1130, 90, 120, "DATABASE", true);
          K.pop(tl, K.txt(svg, 700, 1058, "THE SAME VALUE, MANY TIMES", "lab mid sm"), C.same - 0.15);
          K.punch(tl, d, C.once - 0.05, 1.08);
          K.popIn(tl, G.pill(svg, 540, 1470, "STAMPEDE", { align: "mid", size: 34, h: 60 }), C.stampede - 0.1);
''')
FR["05-lock"] = dict(note="Fix one: a lock. The first request rebuilds it. The rest wait, or get the old value.", body='''
          var lk = K.lock(svg, 470, 1170, 1.3);
          K.popIn(tl, lk, C.lock - 0.1);
          var first = el("g", {}, svg);
          el("circle", { cx: 160, cy: 1170, r: 12, class: "fg" }, first);
          K.arrow(first, [190, 1170], [400, 1170]);
          K.arrow(first, [540, 1170], [720, 1170]);
          K.db(first, 820, 1110, 70, 100, "DATABASE");
          K.txt(first, 300, 1140, "FIRST", "lab-fg mid sm");
          K.pop(tl, first, C.first - 0.2);
          var rest = el("g", {}, svg);
          [0, 1, 2, 3, 4].forEach(function (k) { el("circle", { cx: 160 + k * 50, cy: 1330, r: 10, class: "fg" }, rest); });
          K.txt(rest, 260, 1400, "THE REST WAIT", "lab-fg mid sm");
          K.pop(tl, rest, C.rest - 0.2);
          K.pop(tl, G.pill(svg, 720, 1350, "OR GET THE OLD VALUE", { align: "mid", size: 24, h: 44, outline: true }), C.old - 0.15);
''')
FR["06-early"] = dict(note="Fix two: refresh hot keys just before they expire, and add a little random jitter to expiry times.", body='''
          K.txt(svg, 150, 1060, "TIME →", "lab sm");
          var bar = el("g", {}, svg);
          el("path", { d: "M150 1130H930", class: "bar-t" }, bar);
          el("path", { d: "M900 1100V1160", class: "ln-fg" }, bar);
          K.txt(bar, 900, 1200, "EXPIRY", "lab mid sm");
          var r = el("g", {}, svg);
          el("path", { d: "M780 1100V1160", class: "ln-fg" }, r);
          G.pill(r, 780, 1080, "REFRESH", { align: "mid", size: 22, h: 40 });
          K.pop(tl, r, C.refresh - 0.15);
          var jit = el("g", {}, svg);
          [["key A", 820], ["key B", 690], ["key C", 905], ["key D", 760]].forEach(function (k, i) {
            var y = 1290 + i * 52;
            K.txt(jit, 150, y + 10, k[0], "k-code-d");
            el("path", { d: "M300 " + y + "H" + k[1], class: "bar-f" }, jit);
          });
          K.pop(tl, jit, C.jitter - 0.2);
          K.pop(tl, K.txt(svg, 940, 1520, "EXPIRIES SPREAD OUT", "lab-fg end sm"), C.times - 0.15);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"hot": "hot", "cache": "cache", "expire": "expire", "database": "database",
                                  "pays": "pays"}, {}),
    ("f02-hot", "02-hot.html", {"popular": "popular", "cache": "cache", "database": "database",
                                "barely": "barely", "traffic": "traffic"}, {}),
    ("f03-expire", "03-expire.html", {"timer": "timer", "runs": "runs", "every": "every", "misses": "misses",
                                      "cache": "cache"}, {}),
    ("f04-stampede", "04-stampede.html", {"database": "database", "rebuild": "rebuild", "same": "same",
                                          "once": "once", "stampede": "stampede"}, {}),
    ("f05-lock", "05-lock.html", {"lock": "lock", "first": "first", "rebuilds": "rebuilds", "rest": "rest",
                                  "wait": "wait", "old": "old"}, {}),
    ("f06-early", "06-early.html", {"refresh": "refresh", "hot": "hot", "expire": "expire", "jitter": "jitter",
                                    "times": "times"}, {}),
    ("f07-recap", "07-recap.html", {"expires": "expires", "stampedes": "stampedes", "rebuild": "rebuild",
                                    "early": "early"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n62": "sixty-two"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"hot", "cache", "expire", "database", "pays"},
    {"popular", "cache", "barely"},
    {"timer", "every", "misses"},
    {"all", "rebuild", "same", "once", "stampede"},
    {"lock", "first", "rebuilds", "wait", "old"},
    {"refresh", "before", "random", "jitter"},
    {"expires", "stampedes", "one", "rebuild", "early"},
    {"save", "follow", "part", "sixty-two"},
]

EPISODE = "61"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["HOT", "EXPIRE", "RUSH", "LOCK", "EARLY"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["A HOT KEY", "IT EXPIRES", "THE STAMPEDE", "FIX: A LOCK", "FIX: REFRESH EARLY"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("expires", 1), ("stampedes", 2), ("rebuild", 3), ("early", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["ONE KEY EXPIRES", "EVERYONE STAMPEDES", "ONE REQUEST REBUILDS", "REFRESH EARLY"],
            ["expires", "stampedes", "rebuild", "early"], "LET ONE REBUILD, REFRESH EARLY", "early")
write_close(EP, 62, "sixty-two")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep61 templates written")
