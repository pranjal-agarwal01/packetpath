import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd47-thundering-herd"

# A pattern episode, no numbers: the herd is a grid of small clients, the fixes are a spread-out timeline (jitter)
# and a staircase of traffic share (gradual ramp-up).
SCENE = KIT + r'''// Episode 47's picture: the herd is a block of small client figures; they rush one server cube.
var TH = (function () {
  var el = G.el;
  // a cols x rows block of small people from (x0, y0); dim draws them grey; returns the group with .people
  function herd(parent, x0, y0, cols, rows, dx, dy, s, dim) {
    var g = el("g", {}, parent);
    g.people = [];
    for (var r = 0; r < rows; r++) for (var c = 0; c < cols; c++) {
      g.people.push(K.person(g, x0 + c * dx + (r % 2) * dx * 0.5, y0 + r * dy, s, dim));
    }
    return g;
  }
  return { herd: herd };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): never let every client reconnect at once.", body='''
          var lines = el("g", {}, svg);
          [1080, 1170, 1260, 1350].forEach(function (y) { K.arrow(lines, [470, y], [700, 1215], "ln"); });
          var h = TH.herd(svg, 170, 1090, 3, 4, 90, 90, 0.42, false);
          var srv = K.server(svg, 820, 1190, 100, "YOUR SERVER");
          var q = G.pill(svg, 540, 1450, "ALL AT ONCE", { align: "mid", size: 30, h: 54 });
          K.punch(tl, h, C.every - 0.05, 1.05);
          K.punch(tl, q, C.once - 0.05, 1.06);
          K.punch(tl, srv, C.crash - 0.05, 1.06);
''')
FR["02-waiters"] = dict(note="A thundering herd is many waiters woken by one event, like your server coming back after an outage.", body='''
          var sleep = TH.herd(svg, 170, 1110, 4, 3, 100, 110, 0.45, true);
          var awake = TH.herd(svg, 170, 1110, 4, 3, 100, 110, 0.45, false);
          K.pop(tl, K.txt(svg, 330, 1440, "MANY WAITERS", "lab-fg mid"), C.many - 0.15);
          K.reveal(tl, awake, C.woken - 0.05, 0.4);
          var srv = K.server(svg, 800, 1180, 100, null);
          var up = G.pill(svg, 800, 1380, "BACK UP", { align: "mid", size: 30, h: 54 });
          K.pop(tl, up, C.event - 0.15);
          K.light(tl, srv, C.server - 0.05);
''')
FR["03-rush"] = dict(note="The moment it's up, every client rushes in together, in the same second.", body='''
          var lines = el("g", {}, svg), mv = el("g", {}, svg);
          var ys = [1080, 1160, 1240, 1320];
          ys.forEach(function (y) { K.seg(lines, [300, y], [700, 1200], "ln-dim"); });
          ys.forEach(function (y) { K.person(svg, 220, y - 10, 0.36, false); });
          var srv = K.server(svg, 820, 1180, 100, "SERVER");
          ys.forEach(function (y) { K.travel(tl, K.packet(mv), [300, y - 20], [700, 1180], C.rushes - 0.15, 0.7); });
          K.pop(tl, G.pill(svg, 540, 1440, "THE SAME SECOND", { align: "mid", size: 30, h: 54 }), C.same - 0.15);
''')
FR["04-overload"] = dict(note="The server can't handle them all at once. Requests time out, and it falls over again.", body='''
          var srv = K.server(svg, 300, 1150, 110, null);
          K.txt(svg, 690, 1060, "LOAD", "lab-fg mid");
          var m = K.meter(svg, 500, 1110, 380, 0.3);
          tl.fromTo(m.fill, { attr: { d: "M500 1110H614" } }, { attr: { d: "M500 1110H880" }, duration: 0.8, ease: "power2.in", immediateRender: false }, K.at(C.handle - 0.2));
          var to = el("g", {}, svg);
          [[620, 1210], [770, 1280]].forEach(function (p) { G.pill(to, p[0], p[1], "TIMEOUT", { align: "mid", size: 24, h: 44, outline: true }); });
          K.pop(tl, to, C.time - 0.15);
          var x = K.cross(svg, 380, 1080, 26);
          K.popIn(tl, x, C.falls - 0.1);
          K.pop(tl, G.pill(svg, 540, 1430, "DOWN AGAIN", { align: "mid", size: 30, h: 54 }), C.again - 0.15);
''')
FR["05-jitter"] = dict(note="Fix one: jitter. Each client waits a random delay first, so the arrivals spread out.", body='''
          var ax = el("g", {}, svg);
          el("path", { d: "M170 1330H910", class: "ln-fg" }, ax);
          G.arrowHead(ax, 910, 1330, 0, "ln-fg");
          K.txt(ax, 880, 1380, "TIME", "lab mid sm");
          K.txt(ax, 250, 1380, "BACK UP", "lab mid sm");
          K.pop(tl, G.pill(svg, 540, 1060, "JITTER: A RANDOM DELAY EACH", { align: "mid", size: 26, h: 48 }), C.jitter - 0.15);
          var xs = [300, 470, 360, 760, 560, 840, 650, 420];
          xs.forEach(function (x, i) {
            var d = el("circle", { cx: 250, cy: 1300 - i * 22, r: 11, class: "fg" }, svg);
            tl.fromTo(d, { attr: { cx: 250, cy: 1300 - i * 22 } }, { attr: { cx: x, cy: 1300 }, duration: 0.7, ease: "power2.inOut", immediateRender: false }, K.at(C.random - 0.1 + i * 0.06));
          });
          K.pop(tl, K.txt(svg, 540, 1460, "ARRIVALS SPREAD OUT", "lab-fg mid"), C.spread - 0.15);
''')
FR["06-ramp"] = dict(note="Fix two: let traffic back in slowly, a small share at a time, while the server warms up.", body='''
          K.txt(svg, 540, 1060, "SHARE OF TRAFFIC LET IN", "lab-fg mid");
          var steps = [[C.slowly, 0.25], [C.small, 0.5], [C.time, 0.75], [C.warms, 1.0]];
          steps.forEach(function (s, i) {
            var h = 300 * s[1], x = 230 + i * 170;
            var b = el("rect", { x: x, y: 1400 - h, width: 120, height: h, rx: 8, class: i == 3 ? "card-fg" : "card" }, svg);
            K.pop(tl, b, s[0] - 0.15);
          });
          el("path", { d: "M190 1400H890", class: "ln" }, svg);
          K.pop(tl, G.pill(svg, 540, 1455, "WHILE IT WARMS UP", { align: "mid", size: 26, h: 46, outline: true }), C.warms);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"never": "never", "every": "every", "client": "client",
                                  "reconnect": "reconnect", "once": "once", "thundering": "thundering",
                                  "herd": "herd", "crash": "crash"}, {}),
    ("f02-waiters", "02-waiters.html", {"thundering": "thundering", "herd": "herd", "many": "many",
                                        "waiters": "waiters", "woken": "woken", "event": "event",
                                        "server": "server", "outage": "outage"}, {}),
    ("f03-rush", "03-rush.html", {"moment": "moment", "every": "every", "client": "client", "rushes": "rushes",
                                  "together": "together", "same": "same", "second": "second"}, {}),
    ("f04-overload", "04-overload.html", {"server": "server", "handle": "handle", "once": "once",
                                          "requests": "requests", "time": "time", "falls": "falls",
                                          "again": "again"}, {}),
    ("f05-jitter", "05-jitter.html", {"fix": "fix", "jitter": "jitter", "each": "each", "waits": "waits",
                                      "random": "random", "delay": "delay", "arrivals": "arrivals",
                                      "spread": "spread"}, {}),
    ("f06-ramp", "06-ramp.html", {"fix": "fix", "traffic": "traffic", "slowly": "slowly", "small": "small",
                                  "share": "share", "time": "time", "server": "server", "warms": "warms"}, {}),
    ("f07-recap", "07-recap.html", {"event": "event", "second": "second", "crash": "crash",
                                    "spread": "spread"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n48": "forty-eight"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"never", "every", "reconnect", "once", "thundering", "herd", "crash"},
    {"thundering", "herd", "many", "waiters", "woken", "one", "event"},
    {"every", "client", "rushes", "together", "same", "second"},
    {"can't", "once", "time", "out", "falls", "again"},
    {"jitter", "random", "delay", "spread"},
    {"slowly", "small", "share", "warms"},
    {"event", "second", "crash", "spread", "herd"},
    {"save", "follow", "part", "forty-eight"},
]

EPISODE = "47"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["WAIT", "RUSH", "CRASH", "JITTER", "RAMP"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["MANY WAITERS", "ALL AT ONCE", "DOWN AGAIN", "ADD JITTER", "RAMP UP SLOWLY"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("event", 0), ("second", 1), ("crash", 2)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["SAME EVENT", "SAME SECOND", "SAME CRASH"], ["event", "second", "crash"],
            "SPREAD THE HERD OUT", "spread")
write_close(EP, 48, "forty-eight")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep47 templates written")
