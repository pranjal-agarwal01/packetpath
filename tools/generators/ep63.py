import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd63-data-model"

# Standard relational modelling; the photo app is an example (simplified).
SCENE = KIT + r'''// Episode 63's picture: tables are cards of monospace rows (name first, then fields); links are arrows between rows.
var DM = (function () {
  function table(parent, x0, y0, w, name, fields, lh) {
    return K.sheet(parent, x0, y0, w, [{ t: name, c: "lab-fg" }].concat(fields.map(function (f) { return { t: f, c: "k-code" }; })), { lh: lh || 48 });
  }
  return { table: table };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): before you draw servers, sketch your data model.", body='''
          var sv = el("g", { opacity: 0.35 }, svg);
          K.server(sv, 230, 1080, 60, null);
          K.server(sv, 230, 1230, 60, null);
          K.txt(sv, 230, 1380, "SERVERS: LATER", "lab mid sm");
          var u = DM.table(svg, 420, 1030, 230, "USERS", ["id", "name"]);
          var p = DM.table(svg, 700, 1030, 250, "PHOTOS", ["id", "user_id", "url"]);
          var a = K.arrow(svg, [700, 1150], [652, 1100]);
          var q = G.pill(svg, 680, 1400, "DATA MODEL FIRST", { align: "mid", size: 28, h: 50 });
          K.punch(tl, u, C.data - 0.05, 1.05);
          K.punch(tl, p, C.model - 0.05, 1.05);
          K.punch(tl, q, C.four - 0.05, 1.05);
''')
FR["02-nouns"] = dict(note="One: find the nouns. For a photo app, that's users, photos, likes and follows.", body='''
          K.pop(tl, K.phone(svg, 540, 1100, "A PHOTO APP", 0.9), C.photo - 0.2);
          [[C.users, 240, "USERS"], [C.photos, 440, "PHOTOS"], [C.likes, 640, "LIKES"], [C.follows, 850, "FOLLOWS"]].forEach(function (r) {
            K.popIn(tl, G.pill(svg, r[1], 1360, r[2], { align: "mid", size: 26, h: 48 }), r[0] - 0.1);
          });
          K.pop(tl, K.txt(svg, 540, 1450, "THE NOUNS", "lab mid"), C.nouns - 0.1);
''')
FR["03-tables"] = dict(note="Two: each noun becomes a table, with an ID and only the fields you really need.", body='''
          var u = DM.table(svg, 160, 1040, 360, "USERS", ["id", "name", "joined_at"], 52);
          var p = DM.table(svg, 560, 1040, 360, "PHOTOS", ["id", "user_id", "url"], 52);
          K.pop(tl, u, C.table - 0.2);
          K.pop(tl, p, C.table);
          var hi = el("g", {}, svg);
          el("rect", { x: 172, y: 1102, width: 336, height: 46, rx: 6, class: "dm-hi" }, hi);
          el("rect", { x: 572, y: 1102, width: 336, height: 46, rx: 6, class: "dm-hi" }, hi);
          K.reveal(tl, hi, C.id - 0.1);
          K.pop(tl, G.pill(svg, 540, 1400, "ONLY THE FIELDS YOU NEED", { align: "mid", size: 26, h: 48, outline: true }), C.need - 0.15);
''')
FR["04-links"] = dict(note="Three: draw the links. One user has many photos, so each photo stores its user's ID.", body='''
          var u = DM.table(svg, 150, 1060, 300, "USERS", ["id", "name"], 52);
          var ps = [1030, 1180, 1330].map(function (y, i) { return DM.table(svg, 640, y, 290, "PHOTO " + (i + 1), ["user_id"], 46); });
          var links = el("g", {}, svg);
          [1084, 1234, 1384].forEach(function (y) { K.arrow(links, [640, y + 18], [452, 1140], "ln-fg"); });
          K.reveal(tl, links, C.links - 0.1, 0.4);
          K.pop(tl, G.pill(svg, 300, 1330, "ONE → MANY", { align: "mid", size: 28, h: 50 }), C.many - 0.15);
          K.pop(tl, K.txt(svg, 300, 1420, "PHOTO STORES USER_ID", "lab-fg mid sm"), C.stores - 0.1);
''')
FR["05-m2m"] = dict(note="Many-to-many, like users following users, gets its own table: follower and followee.", body='''
          var a = DM.table(svg, 130, 1080, 230, "USERS", ["id"]);
          var b = DM.table(svg, 720, 1080, 230, "USERS", ["id"]);
          var f = DM.table(svg, 390, 1220, 300, "FOLLOWS", ["follower_id", "followee_id"], 52);
          K.pop(tl, f, C.own - 0.15);
          var l1 = K.arrow(svg, [390, 1300], [300, 1190]);
          var l2 = K.arrow(svg, [690, 1352], [780, 1190]);
          K.drawArrow(tl, l1, C.follower - 0.1, 0.35);
          K.drawArrow(tl, l2, C.followee - 0.1, 0.35);
          K.pop(tl, K.txt(svg, 540, 1060, "MANY TO MANY", "lab-fg mid"), 0.1);
''')
FR["06-reads"] = dict(note="Four: ask how you'll read it. A profile loads photos by user and time, so index those two.", body='''
          K.pop(tl, K.phone(svg, 220, 1180, "PROFILE", 0.9), C.profile - 0.15);
          var p = DM.table(svg, 420, 1050, 500, "PHOTOS", ["user_id", "created_at", "url"], 52);
          var hi = el("rect", { x: 432, y: 1112, width: 476, height: 98, rx: 8, class: "dm-hi" }, svg);
          K.reveal(tl, hi, C.user - 0.1);
          K.pop(tl, G.pill(svg, 670, 1350, "INDEX (user_id, created_at)", { align: "mid", size: 24, h: 46 }), C.index - 0.15);
          K.pop(tl, K.txt(svg, 540, 1450, "DESIGN FOR YOUR READS", "lab-fg mid"), C.two - 0.1);
''')

CSS = '''
.dm-hi { fill: none; stroke: #f2f2f0; stroke-width: 3; stroke-dasharray: 8 6; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"before": "before", "draw": "draw", "servers": "servers", "sketch": "sketch",
                                  "data": "data", "model": "model", "four": "four", "steps": "steps"}, {}),
    ("f02-nouns", "02-nouns.html", {"find": "find", "nouns": "nouns", "photo": "photo", "users": "users",
                                    "photos": "photos", "likes": "likes", "follows": "follows"}, {}),
    ("f03-tables", "03-tables.html", {"noun": "noun", "table": "table", "id": "id", "fields": "fields",
                                      "need": "need"}, {}),
    ("f04-links", "04-links.html", {"draw": "draw", "links": "links", "user": "user", "many": "many",
                                    "photos": "photos", "stores": "stores"}, {}),
    ("f05-m2m", "05-m2m.html", {"users": "users", "following": "following", "own": "own", "table": "table",
                                "follower": "follower", "followee": "followee"}, {}),
    ("f06-reads", "06-reads.html", {"four": "four", "read": "read", "profile": "profile", "loads": "loads",
                                    "photos": "photos", "user": "user", "time": "time", "index": "index",
                                    "two": "two"}, {}),
    ("f07-recap", "07-recap.html", {"nouns": "nouns", "tables": "tables", "links": "links", "reads": "reads",
                                    "store": "store"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n64": "sixty-four"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"before", "servers", "sketch", "data", "model", "four"},
    {"nouns", "users", "photos", "likes", "follows"},
    {"noun", "table", "id", "only", "need"},
    {"links", "one", "many", "stores", "id"},
    {"many-to-many", "following", "own", "table", "follower", "followee"},
    {"read", "profile", "user", "time", "index"},
    {"nouns", "tables", "links", "reads", "store"},
    {"save", "follow", "part", "sixty-four"},
]

EPISODE = "63"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["NOUNS", "TABLES", "LINKS", "M:N", "READS"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
# Four spoken steps; many-to-many is the second half of step three, so its tag says 03 too.
TAGS = ["THE QUESTION", "STEP 01 · FIND THE NOUNS", "STEP 02 · ONE TABLE EACH", "STEP 03 · ONE TO MANY",
        "STEP 03 · MANY TO MANY", "STEP 04 · INDEX YOUR READS"] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("nouns", 0), ("tables", 1), ("links", 2), ("reads", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["NOUNS", "TABLES", "LINKS", "READS"], ["nouns", "tables", "links", "reads"],
            "SOMETHING TO STORE", "store")
write_close(EP, 64, "sixty-four")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS + CSS)
print("ep63 templates written")
