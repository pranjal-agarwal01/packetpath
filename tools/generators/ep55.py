import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS, tighten_recap

EP = "sd55-quiz-spof"

# A quiz: each panel draws one design with a "?" on it; the single point of failure gets a cross as the answer is said.
SCENE = KIT + r'''// Episode 55's picture: small architecture diagrams; the weak spot is a lit card that gets a cross.
var SP = (function () {
  var el = G.el;
  function box(parent, cx, cy, w, label) {
    var g = K.card(parent, cx, cy, w, 84, null, { lit: true });
    K.txt(g, cx, cy + 10, label, "lab-fg mid");
    return g;
  }
  // the question mark that sits on a design until the answer, then the cross replaces it
  function answer(tl, parent, x, y, tq, ta) {
    var q = K.qmark(parent, x, y, 24);
    K.fade(tl, q, ta - 0.1, 1, 0, 0.2);
    var c = K.cross(parent, x, y, 26);
    K.popIn(tl, c, ta - 0.05);
    return c;
  }
  return { box: box, answer: answer };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): quiz, five designs, one weak spot each.", body='''
          var cards = el("g", {}, svg);
          [[260, 1110], [540, 1110], [820, 1110], [400, 1290], [680, 1290]].forEach(function (p, i) {
            K.card(cards, p[0], p[1], 200, 130, null, { lit: true });
            K.txt(cards, p[0] - 60, p[1] - 30, "0" + (i + 1), "lab mid sm");
            K.qmark(cards, p[0], p[1] + 6, 26);
          });
          var q = G.pill(svg, 540, 1450, "FIND THE SINGLE POINT OF FAILURE", { align: "mid", size: 26, h: 50 });
          K.punch(tl, cards, C.five - 0.05, 1.04);
          K.punch(tl, q, C.single - 0.05, 1.05);
''')
FR["02-lb"] = dict(note="One: two app servers behind one load balancer. The load balancer: if it dies, nothing gets in.", body='''
          var lines = el("g", {}, svg);
          K.seg(lines, [250, 1200], [390, 1200], "ln");
          K.seg(lines, [690, 1200], [780, 1110], "ln");
          K.seg(lines, [690, 1200], [780, 1300], "ln");
          K.cloud(svg, 180, 1200, null, 0.6);
          var lb = SP.box(svg, 540, 1200, 300, "LOAD BALANCER");
          var sv = el("g", {}, svg);
          K.server(sv, 860, 1080, 60, null);
          K.server(sv, 860, 1270, 60, null);
          SP.answer(tl, svg, 685, 1152, 0, C.lb2);
          K.fade(tl, sv, C.dies - 0.05, 1, 0.3, 0.4);
          K.pop(tl, G.pill(svg, 540, 1440, "NOTHING GETS IN", { align: "mid", size: 30, h: 54 }), C.nothing - 0.15);
''')
FR["03-db"] = dict(note="Two: three web servers, one database, no replica. The database: lose it, and everything stops.", body='''
          var lines = el("g", {}, svg);
          [300, 540, 780].forEach(function (x) { K.seg(lines, [x, 1150], [540, 1260], "ln"); });
          [300, 540, 780].forEach(function (x) { K.server(svg, x, 1060, 60, null); });
          var db = K.db(svg, 540, 1270, 80, 80, "ONE DATABASE", true);
          var nr = el("g", {}, svg);
          K.db(nr, 800, 1290, 50, 50, null, false);
          K.cross(nr, 850, 1280, 16);
          K.txt(nr, 800, 1400, "NO REPLICA", "lab mid sm");
          K.pop(tl, nr, C.replica - 0.15);
          SP.answer(tl, svg, 640, 1250, 0, C.db2);
          K.pop(tl, G.pill(svg, 540, 1470, "EVERYTHING STOPS", { align: "mid", size: 28, h: 50 }), C.everything - 0.15);
''')
FR["04-dc"] = dict(note="Three: everything runs in one data center. One power or network outage takes it all down.", body='''
          var dc = el("g", {}, svg);
          el("rect", { x: 200, y: 1030, width: 680, height: 330, rx: 18, class: "sp-dc" }, dc);
          K.txt(dc, 540, 1080, "ONE DATA CENTER", "lab-fg mid");
          var inside = el("g", {}, svg);
          [330, 540, 750].forEach(function (x) { K.server(inside, x, 1170, 60, null); });
          K.pop(tl, dc, C.data - 0.15);
          SP.answer(tl, svg, 860, 1050, 0, C.outage);
          K.fade(tl, inside, C.down - 0.1, 1, 0.25, 0.4);
          K.pop(tl, G.pill(svg, 540, 1440, "POWER OR NETWORK OUT: ALL DOWN", { align: "mid", size: 24, h: 46 }), C.down - 0.1);
''')
FR["05-dns"] = dict(note="Four: your domain uses a single DNS provider. If it fails, lookups for your site fail.", body='''
          var lines = el("g", {}, svg);
          K.seg(lines, [300, 1200], [390, 1200], "ln");
          K.seg(lines, [690, 1200], [790, 1200], "dash");
          K.browser(svg, 210, 1200, 160, 120, null);
          var dns = SP.box(svg, 540, 1200, 300, "DNS PROVIDER");
          K.server(svg, 870, 1170, 70, "YOUR SITE");
          K.pop(tl, K.txt(svg, 540, 1290, "ONLY ONE", "lab mid sm"), C.single - 0.1);
          SP.answer(tl, svg, 685, 1152, 0, C.fails);
          K.pop(tl, G.pill(svg, 540, 1440, "LOOKUPS FAIL", { align: "mid", size: 30, h: 54 }), C.lookups - 0.15);
''')
FR["06-auth"] = dict(note="Five: every login goes through a single auth server. If it's down, nobody can sign in.", body='''
          var lines = el("g", {}, svg);
          K.seg(lines, [300, 1200], [390, 1200], "ln");
          K.seg(lines, [690, 1200], [790, 1200], "ln");
          var ppl = el("g", {}, svg);
          [1110, 1200, 1290].forEach(function (y) { K.person(ppl, 220, y, 0.35, false); });
          var au = SP.box(svg, 540, 1200, 300, "AUTH SERVER");
          var app = K.server(svg, 870, 1170, 70, "THE APP");
          K.pop(tl, K.txt(svg, 540, 1290, "ONE INSTANCE", "lab mid sm"), C.single - 0.1);
          SP.answer(tl, svg, 685, 1152, 0, C.down);
          K.fade(tl, ppl, C.nobody - 0.1, 1, 0.3, 0.4);
          K.pop(tl, G.pill(svg, 540, 1440, "NOBODY CAN SIGN IN", { align: "mid", size: 30, h: 54 }), C.nobody - 0.1);
''')

CSS = '''
.sp-dc { fill: none; stroke: #f2f2f0; stroke-width: 3; stroke-dasharray: 12 9; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"quiz": "quiz", "five": "five", "designs": "designs", "weak": "weak",
                                  "find": "find", "single": "single", "failure": "failure"}, {}),
    ("f02-lb", "02-lb.html", {"two": "two", "servers": "servers", "lb1": "load", "lb2": "load", "dies": "dies",
                              "nothing": "nothing"}, {}),
    ("f03-db", "03-db.html", {"three": "three", "web": "web", "database": "database", "replica": "replica",
                              "db2": "database", "lose": "lose", "everything": "everything"}, {}),
    ("f04-dc", "04-dc.html", {"everything": "everything", "runs": "runs", "data": "data", "center": "center",
                              "power": "power", "outage": "outage", "down": "down"}, {}),
    ("f05-dns", "05-dns.html", {"domain": "domain", "single": "single", "dns": "dns", "provider": "provider",
                                "fails": "fails", "lookups": "lookups"}, {}),
    ("f06-auth", "06-auth.html", {"login": "login", "single": "single", "auth": "auth", "server": "server",
                                  "down": "down", "nobody": "nobody"}, {}),
    ("f07-recap", "07-recap.html", {"anything": "anything", "only": "only", "one": "one", "take": "take",
                                    "down": "down", "how": "how", "get": "get"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n56": "fifty-six"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"quiz", "five", "weak", "spot", "single", "point", "failure"},
    {"load", "balancer", "dies", "nothing"},
    {"database", "replica", "lose", "everything", "stops"},
    {"one", "data", "center", "power", "network", "outage", "down"},
    {"single", "dns", "provider", "fails", "lookups"},
    {"single", "auth", "server", "down", "nobody"},
    {"only", "one", "down", "how", "many"},
    {"save", "follow", "part", "fifty-six"},
]

EPISODE = "55"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["LB", "DB", "SITE", "DNS", "AUTH"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = True  # a quiz: strip labels read "?" until each stage lights, so the cover doesn't give the answers
# Step tag per frame (the recap and close share one); quiz steps don't name themselves early.
TAGS = ["THE QUESTION"] + ["DESIGN 0%d" % (k + 1) for k in range(5)] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("anything", 0), ("only", 1), ("one", 2), ("take", 3), ("down", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["ONE LOAD BALANCER", "ONE DATABASE", "ONE DATA CENTER", "ONE DNS PROVIDER", "ONE AUTH SERVER"],
            ["anything", "only", "one", "take", "down"], "HOW MANY DID YOU GET?", "how")
tighten_recap(EPS, EP)
write_close(EP, 56, "fifty-six")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS + CSS)
print("ep55 templates written")
