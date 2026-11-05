import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd34-quiz-status-codes"

SCENE = KIT + r'''// Episode 34's picture (a quiz): five HTTP status codes as cards (RFC 9110; 429 from RFC 6585). Each step shows one
// code big, then its name as the answer pill, then one small picture of what it means.
var SC = (function () {
  var el = G.el;
  function code(parent, cx, text) {
    var g = K.card(parent, cx, 1170, 150, 110, null, { lit: true });
    K.txt(g, cx, 1190, text, "k-num");
    return g;
  }
  function big(parent, text) { return K.txt(parent, 540, 1120, text, "k-big"); }
  function answer(parent, text) {
    return G.pill(parent, 540, 1220, text, { align: "mid", size: 34, h: 60 });
  }
  return { code: code, big: big, answer: answer };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): five status codes; name all five before I do.", body='''
          var cards = ["200", "301", "404", "429", "503"].map(function (t, k) { return SC.code(svg, 200 + k * 170, t); });
          var qs = [0, 1, 2, 3, 4].map(function (k) { return K.qmark(svg, 200 + k * 170, 1300, 22); });
          var name = G.pill(svg, 540, 1450, "NAME ALL FIVE", { align: "mid", size: 30, h: 54 });
          cards.forEach(function (c, k) { K.punch(tl, c, C.codes - 0.1 + k * 0.07, 1.06); });
          K.punch(tl, name, C.name - 0.05, 1.06);
''')
FR["02-200"] = dict(note="Two hundred: OK. The request worked, and here's what you asked for.", body='''
          SC.big(svg, "200");
          K.popIn(tl, SC.answer(svg, "OK"), C.ok - 0.12);
          var res = el("g", {}, svg);
          K.page(res, 470, 1370, { w: 90, h: 112, lit: true });
          K.check(res, 530, 1325, 18);
          K.txt(res, 590, 1382, "HERE YOU GO", "lab-fg");
          K.pop(tl, res, C.worked - 0.15);
''')
FR["03-301"] = dict(note="Three oh one: moved permanently. The page has a new address; update your links and bookmarks.", body='''
          SC.big(svg, "301");
          K.popIn(tl, SC.answer(svg, "MOVED PERMANENTLY"), C.moved - 0.12);
          var mv = el("g", {}, svg);
          K.txt(mv, 300, 1340, "/old-page", "k-code-d mid", 30);
          K.arrow(mv, [420, 1330], [560, 1330]);
          K.txt(mv, 730, 1340, "/new-page", "k-code mid", 30);
          K.pop(tl, mv, C.new - 0.15);
          K.pop(tl, K.txt(svg, 540, 1430, "UPDATE LINKS + BOOKMARKS", "lab-fg mid"), C.bookmarks - 0.2);
''')
FR["04-404"] = dict(note="Four oh four: not found. The server has nothing at that address.", body='''
          SC.big(svg, "404");
          K.popIn(tl, SC.answer(svg, "NOT FOUND"), C.not - 0.12);
          var none = el("g", {}, svg);
          K.card(none, 540, 1370, 360, 110, "NOTHING HERE", { dash: true });
          K.pop(tl, none, C.nothing - 0.15);
''')
FR["05-429"] = dict(note="Four twenty-nine: too many requests. You've hit a rate limit, so slow down and try later.", body='''
          SC.big(svg, "429");
          K.popIn(tl, SC.answer(svg, "TOO MANY REQUESTS"), C.too - 0.12);
          var lim = el("g", {}, svg);
          K.meter(lim, 330, 1330, 420, 1);
          el("path", { d: "M750 1300V1360", class: "ln-fg" }, lim);
          K.txt(lim, 750, 1290, "LIMIT", "lab-fg mid sm");
          K.pop(tl, lim, C.limit - 0.15);
          K.pop(tl, K.txt(svg, 540, 1430, "SLOW DOWN, TRY LATER", "lab-fg mid"), C.slow - 0.15);
''')
FR["06-503"] = dict(note="Five oh three: service unavailable. The server is overloaded or down for maintenance.", body='''
          SC.big(svg, "503");
          K.popIn(tl, SC.answer(svg, "SERVICE UNAVAILABLE"), C.service - 0.12);
          var srv = K.server(svg, 540, 1350, 70, null);
          var ov = G.pill(svg, 330, 1360, "OVERLOADED", { align: "mid", size: 24, h: 44, outline: true });
          var mt = G.pill(svg, 750, 1360, "MAINTENANCE", { align: "mid", size: 24, h: 44, outline: true });
          K.pop(tl, ov, C.overloaded - 0.15);
          K.pop(tl, mt, C.maintenance - 0.15);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"quiz": "quiz", "five": "five", "status": "status", "codes": "codes",
                                  "name": "name"}, {}),
    ("f02-200", "02-200.html", {"two": "two", "ok": "ok", "request": "request", "worked": "worked",
                                "asked": "asked"}, {}),
    ("f03-301", "03-301.html", {"three": "three", "moved": "moved", "permanently": "permanently", "new": "new",
                                "address": "address", "links": "links", "bookmarks": "bookmarks"}, {}),
    ("f04-404", "04-404.html", {"four": "four", "not": "not", "found": "found", "server": "server",
                                "nothing": "nothing"}, {}),
    ("f05-429", "05-429.html", {"four": "four", "twentynine": "twenty-nine", "too": "too", "many": "many",
                                "rate": "rate", "limit": "limit", "slow": "slow", "later": "later"}, {}),
    ("f06-503", "06-503.html", {"five": "five", "service": "service", "unavailable": "unavailable",
                                "server": "server", "overloaded": "overloaded", "maintenance": "maintenance"}, {}),
    ("f07-recap", "07-recap.html", {"twos": "twos", "threes": "threes", "fours": "fours", "fives": "fives",
                                    "many": "many", "get": "get"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n35": "thirty-five"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"quiz", "five", "status", "codes", "name"},
    {"ok", "worked"},
    {"moved", "permanently", "new", "address", "bookmarks"},
    {"not", "found", "nothing"},
    {"too", "many", "requests", "rate", "limit"},
    {"service", "unavailable", "overloaded", "maintenance"},
    {"twos", "worked", "threes", "moved", "fours", "mistake", "fives", "server's"},
    {"save", "follow", "part", "thirty-five"},
]

EPISODE = "34"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["200", "301", "404", "429", "503"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # the strip shows the codes (the questions), never their names (the answers)
# Step tag per frame (the recap and close share one).
TAGS = ["THE QUESTION"] + ["CODE 0%d" % (k + 1) for k in range(5)] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("twos", 0), ("threes", 1), ("fours", 2), ("fives", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
# No apostrophes in recap items: write_recap turns every ' into ".
write_recap(EP, ["2XX: IT WORKED", "3XX: IT MOVED", "4XX: YOUR MISTAKE", "5XX: SERVER FAULT"],
            ["twos", "threes", "fours", "fives"], "HOW MANY DID YOU GET?", "get")
write_close(EP, 35, "thirty-five")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep34 templates written")
