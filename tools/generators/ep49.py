import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd49-powers-of-two"

# Arithmetic only: 2^10 = 1,024 ~ a thousand, and each +10 in the exponent ~ x1,000. "~" marks every rounding.
SCENE = KIT + r'''// Episode 49's picture: a ladder of four rungs, 2^10 -> 2^40, each a jump of about a thousand.
var PW = (function () {
  var el = G.el;
  // one rung: the power on the left, the size word on the right; g.l and g.r are the two halves
  function rung(parent, y, pow, word, num) {
    var g = el("g", {}, parent);
    g.l = el("g", {}, g);
    K.card(g.l, 270, y, 240, 84, null, { lit: true });
    var t = K.txt(g.l, 250, y + 14, "2", "k-num");
    K.txt(g.l, 300, y - 6, String(pow), "lab-fg mid");
    g.r = el("g", {}, g);
    K.txt(g.r, 420, y + 12, "≈ " + num, "k-code");
    K.txt(g.r, 900, y + 12, word, "lab-fg end");
    return g;
  }
  return { rung: rung };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): never do byte math the slow way; learn four jumps.", body='''
          var slow = el("g", {}, svg);
          K.txt(slow, 540, 1060, "1,048,576 × 1,024 = ?", "k-code-d mid");
          K.strike(tl, slow, 300, 780, 1050, 0.02);
          var ladder = el("g", {}, svg);
          [[10, "KB", "THOUSAND"], [20, "MB", "MILLION"], [30, "GB", "BILLION"], [40, "TB", "TRILLION"]].forEach(function (r, i) {
            var g = el("g", {}, ladder);
            K.card(g, 180 + i * 240, 1260, 200, 150, null, { lit: true });
            K.txt(g, 165 + i * 240, 1275, "2", "k-num");
            K.txt(g, 205 + i * 240, 1235, String(r[0]), "lab-fg mid");
            K.txt(g, 180 + i * 240, 1385, r[1], "lab-fg mid");
          });
          K.txt(svg, 540, 1470, "FOUR JUMPS", "lab-fg mid");
          K.punch(tl, slow, C.slow - 0.05, 1.04);
          K.punch(tl, ladder, C.four - 0.05, 1.05);
''')
FR["02-kilo"] = dict(note="Two to the ten is about a thousand. That's a kilobyte.", body='''
          var p = el("g", {}, svg);
          K.txt(p, 360, 1230, "2", "k-big");
          K.txt(p, 430, 1160, "10", "k-num");
          K.pop(tl, p, C.two - 0.15);
          var eq = el("g", {}, svg);
          K.txt(eq, 600, 1215, "= 1,024", "k-code mid");
          K.pop(tl, eq, C.ten + 0.1);
          var ab = G.pill(svg, 540, 1330, "≈ A THOUSAND", { align: "mid", size: 30, h: 56 });
          K.popIn(tl, ab, C.thousand - 0.1);
          K.pop(tl, K.txt(svg, 540, 1450, "ONE KILOBYTE (KB)", "lab-fg mid"), C.kilobyte - 0.15);
''')
FR["03-jumps"] = dict(note="Every ten more powers of two, multiply by a thousand again: megabyte, gigabyte, terabyte.", body='''
          var rs = [[10, "KB", "1 THOUSAND"], [20, "MB", "1 MILLION"], [30, "GB", "1 BILLION"], [40, "TB", "1 TRILLION"]].map(function (r, i) {
            return PW.rung(svg, 1060 + i * 120, r[0], r[1], r[2]);
          });
          K.pop(tl, rs[0], C.every - 0.15);
          K.pop(tl, K.txt(svg, 960, 1130, "×1000", "lab mid sm"), C.multiply - 0.15);
          K.pop(tl, rs[1], C.megabyte - 0.15);
          K.pop(tl, rs[2], C.gigabyte - 0.15);
          K.pop(tl, rs[3], C.terabyte - 0.15);
''')
FR["04-sizes"] = dict(note="Know your sizes. A character is one byte, a 32-bit int is four, a 64-bit number is eight.", body='''
          var rows = [["'A'", "CHARACTER", 1, "char"], ["42", "32-BIT INT", 4, "int"], ["1731600000", "64-BIT NUMBER", 8, "number"]];
          rows.forEach(function (r, i) {
            var y = 1080 + i * 150, g = el("g", {}, svg);
            K.txt(g, 150, y + 12, r[1], "lab-fg");
            for (var k = 0; k < r[2]; k++) el("rect", { x: 470 + k * 46, y: y - 20, width: 40, height: 40, rx: 6, class: "card-fg" }, g);
            K.txt(g, 470 + r[2] * 46 + 14, y + 10, r[2] + (r[2] > 1 ? " BYTES" : " BYTE"), "lab sm");
            K.pop(tl, g, C[r[3]] - 0.2);
          });
          K.pop(tl, G.pill(svg, 540, 1480, "ONE SQUARE = ONE BYTE", { align: "mid", size: 24, h: 44, outline: true }), C.sizes - 0.15);
''')
FR["05-users"] = dict(note="Now multiply. A million users, one kilobyte each, is about one gigabyte.", body='''
          var a = el("g", {}, svg);
          K.person(a, 230, 1150, 0.8);
          K.txt(a, 230, 1270, "1 MILLION USERS", "lab-fg mid");
          K.pop(tl, a, C.million - 0.15);
          var x = K.txt(svg, 430, 1170, "×", "k-num");
          var b = el("g", {}, svg);
          K.page(b, 600, 1150, { lit: true, w: 100, h: 120 });
          K.txt(b, 600, 1270, "1 KB EACH", "lab-fg mid");
          K.pop(tl, x, C.kilobyte - 0.3);
          K.pop(tl, b, C.kilobyte - 0.15);
          var eq = el("g", {}, svg);
          K.txt(eq, 760, 1170, "=", "k-num");
          K.db(eq, 880, 1110, 70, 90, "≈ 1 GB", true);
          K.pop(tl, eq, C.gigabyte - 0.15);
          K.pop(tl, K.txt(svg, 540, 1440, "10⁶ × 10³ = 10⁹ BYTES", "k-code-d mid"), C.gigabyte + 0.3);
''')
FR["06-rows"] = dict(note="A billion rows of a hundred bytes is a hundred gigabytes. That fits on one disk.", body='''
          var s = K.sheet(svg, 150, 1030, 520, [{ t: "row 1          100 B", c: "k-code-d" }, { t: "row 2          100 B", c: "k-code-d" },
            { t: "...", c: "k-code-d" }, { t: "row 1,000,000,000", c: "k-code" }], { lh: 48 });
          K.pop(tl, s, C.billion - 0.15);
          K.fade(tl, s.rows[0], C.hundred - 0.1, 0.4, 1, 0.25);
          var r = K.txt(svg, 860, 1150, "100 GB", "k-num");
          K.popIn(tl, r, C.gigabytes - 0.1);
          var d = el("g", {}, svg);
          K.card(d, 860, 1330, 220, 130, null, { lit: true });
          el("circle", { cx: 860, cy: 1330, r: 40, class: "ring" }, d);
          el("circle", { cx: 860, cy: 1330, r: 8, class: "fg" }, d);
          K.txt(d, 860, 1450, "ONE DISK", "lab-fg mid");
          K.pop(tl, d, C.disk - 0.2);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"byte": "byte", "slow": "slow", "interview": "interview", "four": "four",
                                  "jumps": "jumps"}, {}),
    ("f02-kilo", "02-kilo.html", {"two": "two", "ten": "ten", "thousand": "thousand", "kilobyte": "kilobyte"}, {}),
    ("f03-jumps", "03-jumps.html", {"every": "every", "ten": "ten", "multiply": "multiply", "thousand": "thousand",
                                    "megabyte": "megabyte", "gigabyte": "gigabyte", "terabyte": "terabyte"}, {}),
    ("f04-sizes", "04-sizes.html", {"sizes": "sizes", "char": "character", "byte": "byte", "int": "int",
                                    "number": "number", "eight": "eight"}, {}),
    ("f05-users", "05-users.html", {"multiply": "multiply", "million": "million", "users": "users",
                                    "kilobyte": "kilobyte", "gigabyte": "gigabyte"}, {}),
    ("f06-rows", "06-rows.html", {"billion": "billion", "rows": "rows", "hundred": "hundred",
                                  "gigabytes": "gigabytes", "disk": "disk"}, {}),
    ("f07-recap", "07-recap.html", {"thousand": "thousand", "million": "million", "billion": "billion",
                                    "trillion": "trillion", "seconds": "seconds"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n50": "fifty"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"byte", "slow", "four", "jumps"},
    {"two", "ten", "thousand", "kilobyte"},
    {"ten", "thousand", "megabyte", "gigabyte", "terabyte"},
    {"sizes", "byte", "four", "eight"},
    {"multiply", "million", "kilobyte", "gigabyte"},
    {"billion", "hundred", "gigabytes", "disk"},
    {"thousand", "million", "billion", "trillion", "four", "jumps", "seconds"},
    {"save", "follow", "part", "fifty"},
]

EPISODE = "49"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["2^10", "JUMP", "SIZES", "USERS", "ROWS"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["TWO TO THE TEN", "THE FOUR JUMPS", "KNOW YOUR SIZES", "MULTIPLY", "ONE MORE"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("thousand", 0), ("million", 1), ("billion", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["THOUSAND · KB", "MILLION · MB", "BILLION · GB", "TRILLION · TB"],
            ["thousand", "million", "billion", "trillion"], "FOUR JUMPS, SECONDS OF MATH", "seconds")
write_close(EP, 50, "fifty")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep49 templates written")
