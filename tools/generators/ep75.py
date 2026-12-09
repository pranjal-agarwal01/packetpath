import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd75-hld-diagram"

# Interview method: the standard building blocks (client, load balancer, stateless app servers, database, cache),
# then one request traced through them. No numbers beyond the hook's scenario ("ten minutes in").
SCENE = KIT + r'''// Episode 75's picture: one high-level diagram that grows a box per step, in the same place every time.
var HD = (function () {
  var el = G.el;
  var Y = 1150;
  // each part draws into its own group so a panel can show the earlier parts and reveal the new one
  function client(p) { var g = el("g", {}, p); K.phone(g, 140, Y, "CLIENT", 0.8); return g; }
  function lb(p) {
    var g = el("g", {}, p);
    K.arrow(g, [205, Y], [300, Y], "ln");
    K.card(g, 380, Y, 150, 90, "LB", { lit: true, size: 30 });
    K.txt(g, 380, Y + 110, "LOAD BAL.", "lab mid sm");
    return g;
  }
  function app(p) {
    var g = el("g", {}, p);
    K.arrow(g, [460, Y], [555, Y], "ln");
    [-80, 0, 80].forEach(function (d) { K.card(g, 630, Y + d, 140, 60, "APP", { lit: true, size: 24 }); });
    return g;
  }
  function db(p) {
    var g = el("g", {}, p);
    K.arrow(g, [705, Y + 50], [830, Y + 90], "ln");
    K.db(g, 920, Y + 50, 72, 90, null, true);
    K.txt(g, 920, Y + 220, "DATABASE", "lab-fg mid sm");
    return g;
  }
  function cache(p) {
    var g = el("g", {}, p);
    K.arrow(g, [705, Y - 60], [835, Y - 110], "ln");
    K.card(g, 920, Y - 120, 150, 70, "CACHE", { lit: true, size: 24 });
    return g;
  }
  var PARTS = [client, lb, app, db, cache];
  // draws parts [0, n) and returns them in a list
  function upto(p, n) { return PARTS.slice(0, n).map(function (f) { return f(p); }); }
  return { upto: upto, client: client, lb: lb, app: app, db: db, cache: cache, Y: Y };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): ten minutes into a design interview you need one diagram; draw these five boxes first.", body='''
          var d = el("g", {}, svg);
          HD.upto(d, 5);
          K.txt(svg, 100, 1385, "10 MINUTES IN", "lab-fg");
          var p = G.pill(svg, 540, 1450, "DRAW THESE 5 BOXES FIRST", { align: "mid", size: 30, h: 54 });
          K.punch(tl, d, C.diagram - 0.05, 1.03);
          K.punch(tl, p, C.five - 0.05, 1.06);
''')
FR["02-client"] = dict(note="Start with the client: the phone or browser making the request.", body='''
          var c = HD.client(svg);
          K.pop(tl, c, C.client - 0.15);
          var b = K.browser(svg, 140, 1400, 170, 110, null);
          K.pop(tl, b, C.browser - 0.15);
          K.popIn(tl, G.pill(svg, 640, 1400, "WHERE THE REQUEST STARTS", { align: "mid", size: 26, h: 48, outline: true }), C.request - 0.12);
''')
FR["03-lb"] = dict(note="Then a load balancer, spreading traffic across stateless app servers.", body='''
          HD.client(svg);
          var l = HD.lb(svg);
          K.pop(tl, l, C.load - 0.15);
          var a = HD.app(svg);
          K.pop(tl, a, C.app - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1420, "STATELESS: ANY ONE CAN ANSWER", { align: "mid", size: 26, h: 48 }), C.stateless - 0.1);
''')
FR["04-db"] = dict(note="Behind them, the database, the one place the data really lives.", body='''
          HD.upto(svg, 3);
          var d = HD.db(svg);
          K.pop(tl, d, C.database - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1450, "WHERE THE DATA LIVES", { align: "mid", size: 28, h: 52 }), C.lives - 0.15);
''')
FR["05-cache"] = dict(note="Add a cache in front of it for the hot reads.", body='''
          HD.upto(svg, 4);
          var c = HD.cache(svg);
          K.pop(tl, c, C.cache - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1450, "FOR THE HOT READS", { align: "mid", size: 28, h: 52 }), C.hot - 0.12);
''')
FR["06-trace"] = dict(note="Then trace one request through every box, out loud.", body='''
          HD.upto(svg, 5);
          var pk = K.packet(svg, 24);
          var t = K.travel(tl, pk, [140, HD.Y - 20], [380, HD.Y - 20], C.trace, 0.5);
          t = K.travel(tl, pk, [380, HD.Y - 20], [630, HD.Y - 20], t, 0.5);
          t = K.travel(tl, pk, [630, HD.Y - 20], [920, HD.Y - 140], t, 0.5);
          K.popIn(tl, G.pill(svg, 540, 1450, "SAY EACH HOP OUT LOUD", { align: "mid", size: 28, h: 52 }), C.loud - 0.15);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"ten": "ten", "minutes": "minutes", "interview": "interview", "diagram": "diagram",
                                  "five": "five", "boxes": "boxes"}, {}),
    ("f02-client", "02-client.html", {"start": "start", "client": "client", "phone": "phone", "browser": "browser",
                                      "request": "request"}, {}),
    ("f03-lb", "03-lb.html", {"load": "load", "balancer": "balancer", "traffic": "traffic",
                              "stateless": "stateless", "app": "app", "servers": "servers"}, {}),
    ("f04-db", "04-db.html", {"behind": "behind", "database": "database", "place": "place", "data": "data",
                              "lives": "lives"}, {}),
    ("f05-cache", "05-cache.html", {"add": "add", "cache": "cache", "front": "front", "hot": "hot",
                                    "reads": "reads"}, {}),
    ("f06-trace", "06-trace.html", {"trace": "trace", "request": "request", "box": "box", "loud": "loud"}, {}),
    ("f07-recap", "07-recap.html", {"five": "five", "request": "request", "details": "details", "after": "after"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "this", "follow": "follow",
                                    "n76": "seventy-six"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"ten", "minutes", "interview", "diagram", "five", "boxes"},
    {"client", "phone", "browser", "request"},
    {"load", "balancer", "stateless", "app", "servers"},
    {"database", "data", "lives"},
    {"cache", "hot", "reads"},
    {"trace", "one", "request", "every", "box", "loud"},
    {"five", "boxes", "one", "request", "details"},
    {"save", "follow", "part", "seventy-six"},
]

EPISODE = "75"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["CLIENT", "SERVE", "DATA", "CACHE", "TRACE"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["THE CLIENT", "LOAD BALANCER + APP SERVERS", "THE DATABASE", "A CACHE", "TRACE ONE REQUEST"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("five", 0), ("request", 4), ("details", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["FIVE BOXES", "ONE REQUEST", "THEN DETAILS"], ["five", "request", "details"],
            "BOXES FIRST, DETAILS AFTER", "after")
write_close(EP, 76, "seventy-six")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep75 templates written")
