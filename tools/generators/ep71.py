import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd71-newsfeed-part1"

# A generic news feed design, part 1 (posting and storing), simplified: media to object storage, one create-post call,
# one small row per post, time-sortable IDs (Snowflake-style, Episode 31), a separate follows table.
SCENE = KIT + r'''// Episode 71's pictures: a phone with a photo, object storage as a cloud, the post row as a small table.
var NF = (function () {
  var el = G.el;
  // a photo thumbnail: a frame with a sun and two hills, centred on (cx, cy)
  function photo(parent, cx, cy, w) {
    var h = Math.round(w * 0.75), x0 = cx - w / 2, y0 = cy - h / 2, g = el("g", {}, parent);
    el("rect", { x: x0, y: y0, width: w, height: h, rx: 6, class: "card-fg" }, g);
    el("circle", { cx: x0 + w * 0.72, cy: y0 + h * 0.3, r: w * 0.09, class: "ln-fg" }, g);
    el("path", { d: "M" + (x0 + 6) + " " + (y0 + h - 8) + "L" + (x0 + w * 0.35) + " " + (y0 + h * 0.45) + "L" + (x0 + w * 0.6) + " " + (y0 + h - 8) +
      "M" + (x0 + w * 0.5) + " " + (y0 + h * 0.75) + "L" + (x0 + w * 0.7) + " " + (y0 + h * 0.55) + "L" + (x0 + w - 6) + " " + (y0 + h - 8), class: "ln-fg" }, g);
    return g;
  }
  // a phone with a photo on its screen
  function phonePhoto(parent, x, y, label) {
    var g = K.phone(parent, x, y, label, 1.3);
    photo(g, x, y - 14, 90);
    return g;
  }
  return { photo: photo, phonePhoto: phonePhoto };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): you post a photo, and friends see it in seconds. Part one: where it's stored.", body='''
          var ph = NF.phonePhoto(svg, 230, 1100, "YOU POST");
          var ar = K.arrow(svg, [330, 1100], [600, 1100], "ln");
          var fr = el("g", {}, svg);
          [[740, 1000], [880, 1080], [740, 1190]].forEach(function (p) { K.person(fr, p[0], p[1], 0.6); });
          K.txt(fr, 810, 1310, "FRIENDS", "lab-fg mid");
          var p = G.pill(svg, 540, 1440, "PART 1: WHERE IT'S STORED", { align: "mid", size: 30, h: 54 });
          K.punch(tl, ph, C.photo - 0.05, 1.05);
          K.punch(tl, fr, C.friends - 0.05, 1.05);
          K.punch(tl, p, C.stored - 0.05, 1.06);
''')
FR["02-upload"] = dict(note="The photo uploads straight to object storage, not the database.", body='''
          var ph = NF.phonePhoto(svg, 200, 1130, "PHONE");
          var cl = K.cloud(svg, 800, 1020, "OBJECT STORAGE", 1.1);
          var ar = K.arrow(svg, [290, 1080], [660, 1040]);
          K.drawArrow(tl, ar, C.uploads - 0.1, 0.4);
          K.pop(tl, cl, C.object - 0.15);
          var d = el("g", {}, svg);
          K.db(d, 800, 1250, 70, 70, "DATABASE");
          K.cross(d, 880, 1250, 20);
          K.pop(tl, d, C.database - 0.15);
''')
FR["03-api"] = dict(note="The app then calls create post, with your caption and the photo's link.", body='''
          var ph = NF.phonePhoto(svg, 180, 1080, "APP");
          var s = K.server(svg, 880, 1040, 100, "POST SERVICE");
          var ar = K.arrow(svg, [270, 1060], [790, 1060]);
          K.drawArrow(tl, ar, C.calls - 0.1, 0.4);
          var sh = K.sheet(svg, 300, 1180, 520, [{ t: "create post" }, { t: "caption: sunset", c: "k-code-d" },
            { t: "photo: storage link", c: "k-code-d" }]);
          K.pop(tl, sh, C.create - 0.15);
          K.fade(tl, sh.rows[1], C.caption - 0.1, 0.35, 1);
          K.fade(tl, sh.rows[2], C.link - 0.15, 0.35, 1);
''')
FR["04-row"] = dict(note="The post service saves one small row: ID, author, caption, time.", body='''
          var d = K.db(svg, 540, 990, 90, 70);
          K.pop(tl, d, C.saves - 0.2);
          var t = el("g", {}, svg);
          var cols = [["ID", 230], ["AUTHOR", 410], ["CAPTION", 630], ["TIME", 850]];
          el("rect", { x: 140, y: 1150, width: 800, height: 160, rx: 14, class: "card-fg" }, t);
          el("path", { d: "M140 1225H940", class: "ln" }, t);
          cols.forEach(function (c) { K.txt(t, c[1], 1200, c[0], "lab mid sm"); });
          var r = el("g", {}, svg);
          [["1873", 230], ["you", 410], ["sunset", 630], ["10:02", 850]].forEach(function (c) { K.txt(r, c[1], 1283, c[0], "k-code mid"); });
          K.pop(tl, t, C.row - 0.2);
          K.reveal(tl, r, C.id - 0.1);
          K.popIn(tl, G.pill(svg, 540, 1430, "ONE SMALL ROW", { align: "mid", size: 28, h: 52 }), C.time - 0.1);
''')
FR["05-id"] = dict(note="The ID sorts by time, so newest first is cheap.", body='''
          var bar = el("g", {}, svg);
          el("rect", { x: 160, y: 990, width: 760, height: 80, rx: 12, class: "card-fg" }, bar);
          el("rect", { x: 160, y: 990, width: 400, height: 80, rx: 12, class: "pill" }, bar);
          K.txt(bar, 360, 1041, "TIME", "pill-t mid");
          el("path", { d: "M740 990V1070", class: "ln" }, bar);
          K.txt(bar, 650, 1041, "MACHINE", "lab mid sm");
          K.txt(bar, 830, 1041, "COUNT", "lab mid sm");
          K.txt(bar, 540, 1120, "THE POST ID", "lab-fg mid sm");
          K.pop(tl, bar, C.id - 0.15);
          var ls = el("g", {}, svg);
          [["1875  newest", "k-code"], ["1874", "k-code-d"], ["1873", "k-code-d"]].forEach(function (r, i) {
            K.txt(ls, 300, 1220 + i * 56, r[0], r[1]);
          });
          K.arrow(ls, [250, 1190], [250, 1320], "ln");
          K.pop(tl, ls, C.newest - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1450, "SORTED BY ID = BY TIME", { align: "mid", size: 26, h: 50, outline: true }), C.cheap - 0.1);
''')
FR["06-graph"] = dict(note="A follows table knows who should see it. Delivery is part two.", body='''
          var sh = K.sheet(svg, 140, 1000, 460, [{ t: "FOLLOWS", c: "lab-fg" }, { t: "ana  -> you" }, { t: "raj  -> you" },
            { t: "kim  -> you" }]);
          K.pop(tl, sh, C.follows - 0.15);
          var ar = K.arrow(svg, [620, 1130], [740, 1130], "ln");
          K.reveal(tl, ar, C.who - 0.1);
          var fd = K.card(svg, 830, 1130, 180, 150, "FEEDS", { dash: true, size: 28 });
          K.reveal(tl, fd, C.see - 0.1);
          K.pop(tl, G.pill(svg, 540, 1440, "DELIVERY: PART 2", { align: "mid", size: 30, h: 54, outline: true }), C.delivery - 0.12);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"post": "post", "photo": "photo", "friends": "friends", "seconds": "seconds",
                                  "stored": "stored"}, {}),
    ("f02-upload", "02-upload.html", {"photo": "photo", "uploads": "uploads", "object": "object", "storage": "storage",
                                      "database": "database"}, {}),
    ("f03-api", "03-api.html", {"calls": "calls", "create": "create", "caption": "caption", "link": "link"}, {}),
    ("f04-row", "04-row.html", {"service": "service", "saves": "saves", "row": "row", "id": "id",
                                "time": "time"}, {}),
    ("f05-id", "05-id.html", {"id": "id", "sorts": "sorts", "time": "time", "newest": "newest", "cheap": "cheap"}, {}),
    ("f06-graph", "06-graph.html", {"follows": "follows", "table": "table", "who": "who", "see": "see",
                                    "delivery": "delivery", "two": "two"}, {}),
    ("f07-recap", "07-recap.html", {"media": "media", "storage": "storage", "posts": "posts", "rows": "rows",
                                    "small": "small", "fast": "fast"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "this", "follow": "follow", "n72": "seventy-two"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"post", "photo", "friends", "seconds", "stored"},
    {"photo", "object", "storage", "database"},
    {"create", "post", "caption", "link"},
    {"one", "small", "row", "id", "time"},
    {"id", "sorts", "time", "newest", "cheap"},
    {"follows", "table", "who", "delivery"},
    {"media", "storage", "posts", "rows", "fast"},
    {"save", "follow", "part", "seventy-two"},
]

EPISODE = "71"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["UPLOAD", "API", "ROW", "ID", "GRAPH"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["PHOTO TO OBJECT STORAGE", "ONE API CALL", "ONE SMALL ROW", "TIME-SORTED IDS", "WHO FOLLOWS WHOM"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("media", 0), ("rows", 2)]  # spoken name -> stage (0-based)
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["MEDIA TO STORAGE", "POSTS TO ROWS"], ["media", "posts"], "SMALL WRITES STAY FAST", "fast")
write_close(EP, 72, "seventy-two")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep71 templates written")
