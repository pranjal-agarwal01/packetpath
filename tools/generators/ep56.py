import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd56-api-first"

# Interview method (no outside numbers). The photo-app endpoints on screen are made-up examples.
SCENE = KIT + r'''// Episode 56's picture: the API as a card of endpoint lines between a client and the server's boxes.
var AP = (function () {
  var el = G.el;
  // the API card: a title and endpoint rows from (x0, y0)
  function api(parent, x0, y0, w, rows) {
    return K.sheet(parent, x0, y0, w, [{ t: "API", c: "lab-fg" }].concat(rows.map(function (r) { return { t: r, c: "k-code" }; })), { lh: 54 });
  }
  return { api: api };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): stop drawing boxes first; design the API before the database.", body='''
          var a = AP.api(svg, 140, 1020, 470, ["POST /photos", "GET  /feed", "POST /likes"]);
          var d = el("g", {}, svg);
          K.db(d, 820, 1080, 110, 120, "DATABASE");
          K.cross(svg, 900, 1050, 24);
          var p = G.pill(svg, 540, 1400, "API BEFORE DATABASE", { align: "mid", size: 32, h: 58 });
          K.punch(tl, p, C.api - 0.05, 1.06);
          K.punch(tl, a, C.design - 0.05, 1.04);
''')
FR["02-contract"] = dict(note="Right after requirements, write the API. It's the contract: what clients can ask for, and what they get back.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg);
          K.phone(top, 190, 1150, "CLIENT", 0.95);
          var c = K.card(top, 640, 1150, 300, 130, "API", { lit: true, size: 34 });
          K.server(top, 950, 1120, 86, "SERVER");
          K.pop(tl, c, C.write - 0.15);
          var ask = K.arrow(lines, [260, 1115], [480, 1115]);
          var back = K.arrow(lines, [480, 1185], [260, 1185]);
          K.drawArrow(tl, ask, C.ask - 0.2, 0.35);
          K.reveal(tl, K.txt(svg, 370, 1095, "ASK", "lab mid sm"), C.ask - 0.1);
          K.drawArrow(tl, back, C.back - 0.25, 0.35);
          K.reveal(tl, K.txt(svg, 370, 1225, "GET BACK", "lab mid sm"), C.back - 0.1);
          K.pop(tl, G.pill(svg, 540, 1400, "THE CONTRACT", { align: "mid", size: 32, h: 58 }), C.contract - 0.12);
''')
FR["03-calls"] = dict(note="Take a photo app. List the core calls: post a photo, get a user's feed, like a post.", body='''
          K.txt(svg, 540, 1060, "PHOTO APP · CORE CALLS", "lab-fg mid");
          [[C.post, "POST /photos", "UPLOAD"], [C.feed, "GET  /feed", "READ"], [C.like, "POST /likes", "LIKE"]].forEach(function (r, k) {
            var g = el("g", {}, svg), y = 1160 + k * 100;
            el("rect", { x: 200, y: y - 38, width: 680, height: 76, rx: 12, class: "card-fg" }, g);
            K.txt(g, 230, y + 11, r[1], "k-code");
            K.txt(g, 850, y + 9, r[2], "lab end sm");
            K.pop(tl, g, r[0] - 0.12);
          });
''')
FR["04-inout"] = dict(note="For each call, say what goes in and what comes out. The feed takes a user and a cursor, and returns a page of posts.", body='''
          var c = K.card(svg, 540, 1060, 400, 80, null, { lit: true });
          K.txt(c, 540, 1071, "GET /feed", "k-code mid");
          var i = K.sheet(svg, 120, 1160, 400, [{ t: "IN", c: "lab-fg" }, { t: "user_id", c: "k-code" }, { t: "cursor", c: "k-code" }], { lh: 50 });
          var o = K.sheet(svg, 560, 1160, 400, [{ t: "OUT", c: "lab-fg" }, { t: "posts[ ]", c: "k-code" }, { t: "next_cursor", c: "k-code" }], { lh: 50 });
          K.pop(tl, i, C.goes - 0.15);
          K.pop(tl, o, C.comes - 0.15);
          K.punch(tl, i.rows[2], C.cursor - 0.05, 1.06);
          K.punch(tl, o.rows[1], C.page - 0.05, 1.06);
''')
FR["05-hidden"] = dict(note="Now hidden questions surface: how do you page through results, and what if a like is sent twice?", body='''
          K.txt(svg, 540, 1070, "HIDDEN QUESTIONS", "lab-fg mid");
          [[C.page, "HOW DO YOU PAGE?"], [C.like, "A LIKE SENT TWICE?"]].forEach(function (r, k) {
            var g = el("g", {}, svg), y = 1190 + k * 140;
            K.qmark(g, 240, y, 30);
            el("rect", { x: 300, y: y - 44, width: 560, height: 88, rx: 14, class: "card-fg" }, g);
            K.txt(g, 580, y + 11, r[1], "lab-fg mid");
            K.pop(tl, g, r[0] - 0.15);
          });
          K.reveal(tl, K.txt(svg, 540, 1460, "FOUND BEFORE ANY BOX", "lab mid"), C.twice + 0.1);
''')
FR["06-data"] = dict(note="The calls also tell you what data to store, and which reads must be fast. The boxes follow from them.", body='''
          var lines = el("g", {}, svg);
          var a = AP.api(svg, 120, 1020, 380, ["POST /photos", "GET  /feed"]);
          var d = el("g", {}, svg);
          K.db(d, 800, 1030, 100, 100, "PHOTOS");
          K.pop(tl, d, C.store - 0.15);
          var ca = K.card(svg, 800, 1330, 300, 90, "FEED CACHE", { lit: true, size: 26 });
          K.pop(tl, ca, C.fast - 0.15);
          var l1 = K.arrow(lines, [510, 1110], [680, 1080]);
          var l2 = K.arrow(lines, [510, 1166], [640, 1310]);
          K.drawArrow(tl, l1, C.store - 0.3, 0.35);
          K.drawArrow(tl, l2, C.fast - 0.3, 0.35);
          K.pop(tl, G.pill(svg, 310, 1440, "THE BOXES FOLLOW", { align: "mid", size: 26, h: 48, outline: true }), C.boxes - 0.12);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"stop": "stop", "drawing": "drawing", "boxes": "boxes", "design": "design",
                                  "api": "api", "database": "database", "interview": "interview"}, {}),
    ("f02-contract", "02-contract.html", {"requirements": "requirements", "write": "write", "api": "api",
                                          "contract": "contract", "clients": "clients", "ask": "ask",
                                          "back": "back"}, {}),
    ("f03-calls", "03-calls.html", {"photo": "photo", "core": "core", "calls": "calls", "post": "post",
                                    "feed": "feed", "like": "like"}, {}),
    ("f04-inout", "04-inout.html", {"call": "call", "goes": "goes", "comes": "comes", "feed": "feed",
                                    "user": "user", "cursor": "cursor", "returns": "returns", "page": "page"}, {}),
    ("f05-hidden", "05-hidden.html", {"hidden": "hidden", "questions": "questions", "page": "page",
                                      "results": "results", "like": "like", "twice": "twice"}, {}),
    ("f06-data", "06-data.html", {"calls": "calls", "data": "data", "store": "store", "reads": "reads",
                                  "fast": "fast", "boxes": "boxes"}, {}),
    ("f07-recap", "07-recap.html", {"calls": "calls", "inputs": "inputs", "outputs": "outputs", "edge": "edge",
                                    "design": "design", "api": "api", "boxes": "boxes"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n57": "fifty-seven"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"boxes", "api", "database"},
    {"requirements", "api", "contract", "ask", "back"},
    {"photo", "calls", "post", "feed", "like"},
    {"in", "out", "feed", "cursor", "page"},
    {"hidden", "questions", "page", "twice"},
    {"data", "store", "reads", "fast", "boxes"},
    {"calls", "inputs", "outputs", "edge", "api", "boxes"},
    {"save", "follow", "part", "fifty-seven"},
]

EPISODE = "56"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["WHY", "CALLS", "IN/OUT", "EDGES", "DATA"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["THE CONTRACT", "LIST THE CORE CALLS", "INPUTS AND OUTPUTS", "EDGE CASES", "THE BOXES FOLLOW"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("calls", 1), ("inputs", 2), ("edge", 3)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["CALLS", "INPUTS AND OUTPUTS", "EDGE CASES"], ["calls", "inputs", "edge"],
            "API FIRST, THEN THE BOXES", "boxes")
write_close(EP, 57, "fifty-seven")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep56 templates written")
