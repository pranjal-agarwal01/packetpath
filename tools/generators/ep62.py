import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS, tighten_recap

EP = "sd62-photo-storage"

# An estimate with stated assumptions (2 MB a photo, 100 KB of previews, 1 KB of metadata, 3 copies), decimal units.
# (2 + 0.1 + 0.001) TB x 3 = 6.3 TB, said as "about six terabytes".
SCENE = KIT + r'''// Episode 62's picture: back-of-the-envelope maths as a card of lines, a running total that grows step by step,
// and small photo tiles.
var PS = (function () {
  var el = G.el;
  // a photo tile: a frame with a sun and a mountain
  function photo(parent, cx, cy, s) {
    s = s || 1;
    var g = el("g", {}, parent);
    el("rect", { x: cx - 50 * s, y: cy - 38 * s, width: 100 * s, height: 76 * s, rx: 6 * s, class: "card-fg" }, g);
    el("circle", { cx: cx + 22 * s, cy: cy - 14 * s, r: 9 * s, class: "fg" }, g);
    el("path", { d: "M" + (cx - 40 * s) + " " + (cy + 28 * s) + "L" + (cx - 10 * s) + " " + (cy - 4 * s) + "L" + (cx + 12 * s) + " " + (cy + 16 * s) + "L" + (cx + 24 * s) + " " + (cy + 6 * s) + "L" + (cx + 40 * s) + " " + (cy + 28 * s), class: "ln-fg" }, g);
    return g;
  }
  // the running total, bottom right
  function total(parent, text, lit) {
    var g = el("g", {}, parent);
    K.txt(g, 170, 1462, "RUNNING TOTAL", "lab sm");
    G.pill(g, 910, 1453, text, { align: "end", size: 26, h: 46, outline: !lit });
    return g;
  }
  return { photo: photo, total: total };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): don't guess storage for a million photos; use the method.", body='''
          var tiles = el("g", {}, svg);
          for (var r = 0; r < 2; r++) for (var c = 0; c < 5; c++) PS.photo(tiles, 220 + c * 160, 1070 + r * 110, 0.9);
          K.txt(svg, 540, 1290, "× 1,000,000", "k-num");
          var q = K.qmark(svg, 540, 1380, 28);
          var m = G.pill(svg, 540, 1460, "A 30-SECOND METHOD", { align: "mid", size: 28, h: 50 });
          K.punch(tl, q, C.guess - 0.05, 1.15);
          K.punch(tl, m, C.method - 0.05, 1.06);
''')
FR["02-assume"] = dict(note="Start with an assumption, said out loud: each photo is about two megabytes.", body='''
          K.txt(svg, 540, 1060, "ASSUMPTION, SAID OUT LOUD", "lab-fg mid");
          var p = PS.photo(svg, 360, 1220, 1.6);
          K.pop(tl, p, C.photo - 0.2);
          var n = K.txt(svg, 720, 1240, "≈ 2 MB", "k-num");
          K.popIn(tl, n, C.two - 0.12);
          K.txt(svg, 720, 1300, "EACH ORIGINAL", "lab mid sm");
''')
FR["03-multiply"] = dict(note="A million photos times two megabytes is two million megabytes. That's two terabytes.", body='''
          var s = K.card(svg, 540, 1210, 800, 300, null, { lit: true });
          K.txt(svg, 170, 1130, "1,000,000 × 2 MB", "k-code");
          var a = K.txt(svg, 170, 1210, "= 2,000,000 MB", "k-code-d");
          K.reveal(tl, a, C.million2 - 0.2);
          var b = K.txt(svg, 720, 1300, "= 2 TB", "k-num mid");
          K.popIn(tl, b, C.terabytes - 0.2);
          var t = PS.total(svg, "2 TB", true);
          K.reveal(tl, t, C.terabytes);
''')
FR["04-previews"] = dict(note="Add smaller versions for previews. Say a hundred kilobytes per photo: a tenth of a terabyte more.", body='''
          var big = PS.photo(svg, 280, 1130, 1.4);
          var mid = PS.photo(svg, 470, 1150, 0.9);
          var sm = PS.photo(svg, 600, 1160, 0.6);
          K.pop(tl, mid, C.smaller - 0.2);
          K.pop(tl, sm, C.smaller);
          var each = K.txt(svg, 800, 1150, "+100 KB EACH", "k-code mid");
          var line = K.txt(svg, 780, 1290, "+ 0.1 TB", "k-num mid");
          K.reveal(tl, each, C.hundred - 0.2);
          K.popIn(tl, line, C.tenth - 0.15);
          var t0 = PS.total(svg, "2 TB", true);
          K.fade(tl, t0, C.more - 0.15, 1, 0, 0.12);
          K.reveal(tl, PS.total(svg, "2.1 TB", true), C.more - 0.05);
''')
FR["05-metadata"] = dict(note="Metadata is tiny. A kilobyte per photo is just one gigabyte, so it barely moves the total.", body='''
          var rec = K.sheet(svg, 190, 1020, 700, [{ t: "id, owner, time, size", c: "k-code-d" }, { t: "≈ 1 KB PER PHOTO", c: "lab-fg" }], { lh: 54 });
          K.pop(tl, rec, C.metadata - 0.2);
          var n = K.txt(svg, 540, 1300, "= 1 GB", "k-num");
          K.popIn(tl, n, C.gigabyte - 0.15);
          K.reveal(tl, K.txt(svg, 540, 1360, "BARELY MOVES THE TOTAL", "lab mid sm"), C.barely - 0.1);
          PS.total(svg, "2.1 TB", true);
''')
FR["06-copies"] = dict(note="Keep three copies, so one dead disk loses nothing. That brings you to about six terabytes.", body='''
          var disks = [];
          [300, 540, 780].forEach(function (x, i) {
            var d = K.db(svg, x, 1050, 70, 110, "COPY " + (i + 1), true);
            disks.push(d);
            K.pop(tl, d, C.three - 0.2 + i * 0.15);
          });
          var x = K.cross(svg, 300, 1060, 22);
          K.popIn(tl, x, C.dead - 0.12);
          K.fade(tl, disks[0], C.dead, 1, 0.35, 0.3);
          K.txt(svg, 540, 1330, "2.1 TB × 3", "k-code-d mid");
          var t0 = PS.total(svg, "2.1 TB", true);
          K.fade(tl, t0, C.six - 0.2, 1, 0, 0.12);
          var t = el("g", {}, svg);
          PS.total(t, "≈ 6 TB", true);
          K.reveal(tl, t, C.six - 0.1);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"guess": "guess", "storage": "storage", "million": "million",
                                  "photos": "photos", "method": "method"}, {}),
    ("f02-assume", "02-assume.html", {"assumption": "assumption", "photo": "photo", "two": "two",
                                      "megabytes": "megabytes"}, {}),
    ("f03-multiply", "03-multiply.html", {"million": "million", "two": "two", "million2": "million",
                                          "terabytes": "terabytes"}, {}),
    ("f04-previews", "04-previews.html", {"smaller": "smaller", "previews": "previews", "hundred": "hundred",
                                          "tenth": "tenth", "more": "more"}, {}),
    ("f05-metadata", "05-metadata.html", {"metadata": "metadata", "kilobyte": "kilobyte",
                                          "gigabyte": "gigabyte", "barely": "barely"}, {}),
    ("f06-copies", "06-copies.html", {"three": "three", "copies": "copies", "dead": "dead", "six": "six",
                                      "terabytes": "terabytes"}, {}),
    ("f07-recap", "07-recap.html", {"assume": "assume", "multiply": "multiply", "versions": "versions",
                                    "copies": "copies", "six": "six"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n63": "sixty-three"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"guess", "storage", "million", "photos", "thirty-second", "method"},
    {"assumption", "two", "megabytes"},
    {"million", "two", "megabytes", "terabytes"},
    {"smaller", "previews", "hundred", "kilobytes", "tenth"},
    {"metadata", "tiny", "kilobyte", "gigabyte", "barely"},
    {"three", "copies", "dead", "disk", "six", "terabytes"},
    {"assume", "multiply", "versions", "copies", "six", "terabytes"},
    {"save", "follow", "part", "sixty-three"},
]

EPISODE = "62"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["ASSUME", "x 1M", "SIZES", "META", "COPIES"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["ONE ASSUMPTION", "MULTIPLY", "ADD PREVIEWS", "ADD METADATA", "ADD COPIES"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("assume", 0), ("multiply", 1), ("versions", 2), ("copies", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["ASSUME 2 MB", "MULTIPLY: 2 TB", "ADD VERSIONS", "ADD 3 COPIES"],
            ["assume", "multiply", "versions", "copies"], "1M PHOTOS: ABOUT 6 TB", "six")
write_close(EP, 63, "sixty-three")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep62 templates written")
