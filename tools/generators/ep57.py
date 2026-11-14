import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd57-websockets"

# RFC 6455: HTTP/1.1 GET with "Upgrade: websocket", 101 Switching Protocols, then frames both ways on one connection.
SCENE = KIT + r'''// Episode 57's picture: a browser on the left, a server on the right, and the line between them.
var WS = (function () {
  var el = G.el;
  // the two ends; returns {b, s}
  function ends(parent, y) {
    return { b: K.browser(parent, 200, y, 210, 150, "BROWSER"), s: K.server(parent, 880, y - 60, 110, "SERVER") };
  }
  // a thick open line between them; g.line is the path
  function pipe(parent, y) {
    var g = el("g", {}, parent);
    g.line = el("path", { d: "M310 " + y + "H800", class: "ws-pipe" }, g);
    return g;
  }
  return { ends: ends, pipe: pipe };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): don't poll your server every second; open one line and let it talk.", body='''
          var e = WS.ends(svg, 1200);
          var polls = el("g", {}, svg);
          [1060, 1110, 1160].forEach(function (y) { K.arrow(polls, [320, y], [780, y], "ln"); });
          K.txt(polls, 550, 1045, "ANYTHING NEW? × 3", "lab mid sm");
          var p = WS.pipe(svg, 1330);
          K.txt(svg, 550, 1400, "ONE OPEN LINE", "lab-fg mid");
          K.cross(svg, 550, 1205, 20);
          K.punch(tl, polls, C.poll - 0.05, 1.04);
          K.punch(tl, p, C.line - 0.05, 1.06);
''')
FR["02-poll"] = dict(note="Polling means the browser keeps asking, anything new? Most answers are no, and each one costs a request.", body='''
          var e = WS.ends(svg, 1230);
          var rows = el("g", {}, svg);
          for (var i = 0; i < 4; i++) {
            var y = 1060 + i * 70, r = el("g", {}, rows);
            K.arrow(r, [320, y], [780, y], "ln");
            K.txt(r, 550, y - 14, "ANYTHING NEW?", "lab mid sm");
            K.pop(tl, r, C.asking - 0.2 + i * 0.35);
          }
          var no = el("g", {}, svg);
          K.txt(no, 550, 1400, "NO · NO · NO · NO", "lab-fg mid");
          K.pop(tl, no, C.no - 0.2);
          K.pop(tl, G.pill(svg, 550, 1480, "EACH ONE COSTS A REQUEST", { align: "mid", size: 26, h: 46, outline: true }), C.costs - 0.15);
''')
FR["03-upgrade"] = dict(note="A WebSocket starts as a normal HTTP request, with one extra header: upgrade.", body='''
          var e = WS.ends(svg, 1120);
          var a = K.arrow(svg, [320, 1120], [780, 1120]);
          K.drawArrow(tl, a, C.http - 0.15);
          var req = K.sheet(svg, 240, 1275, 600, [{ t: "GET /chat HTTP/1.1", c: "k-code-d" }, { t: "Host: example.com", c: "k-code-d" },
            { t: "Upgrade: websocket", c: "k-code" }], { lh: 48 });
          K.pop(tl, req, C.request - 0.15);
          var hl = el("rect", { x: 255, y: 1390, width: 570, height: 46, rx: 8, class: "ws-hl" }, svg);
          K.reveal(tl, hl, C.upgrade - 0.1, 0.3);
''')
FR["04-101"] = dict(note="The server answers 101, switching protocols, and the connection stays open.", body='''
          var e = WS.ends(svg, 1120);
          var a = K.arrow(svg, [780, 1120], [320, 1120]);
          K.drawArrow(tl, a, C.answers - 0.15);
          var code = G.pill(svg, 550, 1260, "101 SWITCHING PROTOCOLS", { align: "mid", size: 30, h: 56 });
          K.popIn(tl, code, C.r101 - 0.1);
          var p = WS.pipe(svg, 1400);
          G.draw(tl, p.line, K.at(C.open - 0.3), 0.6);
          K.pop(tl, K.txt(svg, 550, 1470, "STAYS OPEN", "lab-fg mid"), C.open - 0.1);
''')
FR["05-push"] = dict(note="Now either side can send a message any time. The server pushes news the moment it happens.", body='''
          var e = WS.ends(svg, 1200);
          var p = WS.pipe(svg, 1200);
          var m1 = K.envelope(svg, 0, 0, 60, true), m2 = K.envelope(svg, 0, 0, 60, true);
          [m1, m2].forEach(function (m) { m.setAttribute("opacity", "0"); });
          K.travel(tl, m1, [360, 1200], [740, 1200], C.either - 0.1, 0.9);
          K.travel(tl, m2, [740, 1200], [360, 1200], C.any - 0.1, 0.9);
          var news = G.pill(svg, 550, 1380, "NEW MESSAGE!", { align: "mid", size: 28, h: 52 });
          K.popIn(tl, news, C.pushes - 0.1);
          K.pop(tl, K.txt(svg, 550, 1460, "THE MOMENT IT HAPPENS", "lab-fg mid sm"), C.moment - 0.15);
''')
FR["06-cost"] = dict(note="The catch: every open line holds server memory, so plan for many long-lived connections.", body='''
          var s = K.server(svg, 820, 1160, 130, "SERVER");
          var lines = el("g", {}, svg);
          for (var i = 0; i < 7; i++) {
            var y = 1040 + i * 50;
            K.seg(lines, [150, y], [720, 1210], "ws-thin");
            el("circle", { cx: 150, cy: y, r: 9, class: "fg" }, lines);
          }
          K.pop(tl, lines, C.open - 0.2);
          var mem = el("g", {}, svg);
          K.txt(mem, 820, 1400, "MEMORY", "lab mid sm");
          var m = K.meter(mem, 700, 1430, 240, 0.15);
          tl.fromTo(m.fill, { attr: { d: "M700 1430H736" } }, { attr: { d: "M700 1430H910" }, duration: 1.2, ease: "power1.out", immediateRender: false }, K.at(C.memory));
          K.pop(tl, mem, C.memory - 0.2);
          K.pop(tl, G.pill(svg, 380, 1490, "PLAN FOR MANY", { align: "mid", size: 26, h: 46, outline: true }), C.many - 0.15);
''')

CSS = '''
.ws-pipe { fill: none; stroke: #f2f2f0; stroke-width: 14; stroke-linecap: round; }
.ws-thin { fill: none; stroke: #8c8c8a; stroke-width: 2.4; }
.ws-hl { fill: none; stroke: #f2f2f0; stroke-width: 3; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"poll": "poll", "server": "server", "second": "second", "line": "line",
                                  "talk": "talk"}, {}),
    ("f02-poll", "02-poll.html", {"polling": "polling", "asking": "asking", "new": "new", "no": "no",
                                  "costs": "costs", "request": "request"}, {}),
    ("f03-upgrade", "03-upgrade.html", {"websocket": "websocket", "http": "http", "request": "request",
                                        "header": "header", "upgrade": "upgrade"}, {}),
    ("f04-101", "04-101.html", {"answers": "answers", "r101": "101", "switching": "switching", "open": "open"}, {}),
    ("f05-push", "05-push.html", {"either": "either", "send": "send", "any": "any", "pushes": "pushes",
                                  "moment": "moment"}, {}),
    ("f06-cost", "06-cost.html", {"catch": "catch", "open": "open", "memory": "memory", "many": "many",
                                  "connections": "connections"}, {}),
    ("f07-recap", "07-recap.html", {"stop": "stop", "upgrade": "upgrade", "open": "open", "talk": "talk"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n58": "fifty-eight"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"poll", "second", "one", "line", "talk"},
    {"polling", "asking", "no", "costs", "request"},
    {"websocket", "http", "header", "upgrade"},
    {"101", "switching", "protocols", "open"},
    {"either", "any", "pushes", "moment"},
    {"catch", "memory", "many", "long-lived"},
    {"stop", "asking", "upgrade", "open", "talk"},
    {"save", "follow", "part", "fifty-eight"},
]

EPISODE = "57"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["POLL", "UPGRADE", "101", "PUSH", "COST"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["POLLING", "THE UPGRADE HEADER", "101 SWITCHING", "PUSH ANY TIME", "THE CATCH"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("stop", 0), ("upgrade", 1), ("open", 2)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["STOP ASKING", "UPGRADE ONCE", "KEEP THE LINE OPEN"], ["stop", "upgrade", "open"],
            "LET THE SERVER TALK", "talk")
write_close(EP, 58, "fifty-eight")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS + CSS)
print("ep57 templates written")
