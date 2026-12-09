import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd74-realtime-push"

# Polling (repeat requests), long polling (RFC 6202: the server holds the request until there is data), server-sent
# events (one long-lived HTTP response, server to client only; HTML EventSource) and WebSockets (RFC 6455, full
# duplex). "One-way: SSE, two-way: WebSockets" is shown as a rule of thumb.
SCENE = KIT + r'''// Episode 74's picture: a phone on the left and a server on the right, the same in every step, so only the traffic
// between them changes.
var RT = (function () {
  var el = G.el;
  // the two ends; returns {p, s}
  function ends(parent) {
    return { p: K.phone(parent, 170, 1150, "APP", 0.85), s: K.server(parent, 900, 1080, 110, "SERVER") };
  }
  return { ends: ends };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): your chat app shows a new message instantly; four ways to push it.", body='''
          var ph = el("g", {}, svg);
          K.phone(ph, 540, 1090, null, 1.1);
          el("rect", { x: 500, y: 1030, width: 76, height: 34, rx: 10, class: "card-fg" }, ph);
          el("rect", { x: 504, y: 1078, width: 60, height: 34, rx: 10, class: "card" }, ph);
          var ways = el("g", {}, svg);
          ["POLL", "LONG POLL", "SSE", "WEBSOCKET"].forEach(function (s, k) {
            K.card(ways, 195 + k * 230, 1290, 210, 76, s, { lit: true, size: 22 });
          });
          var p = G.pill(svg, 540, 1430, "4 WAYS TO PUSH IT", { align: "mid", size: 30, h: 54 });
          K.punch(tl, ph, C.message - 0.05, 1.05);
          K.punch(tl, ways, C.four - 0.05, 1.04);
          K.punch(tl, p, C.push - 0.05, 1.06);
''')
FR["02-poll"] = dict(note="Polling: the app asks every few seconds. Most answers are empty.", body='''
          var e = RT.ends(svg);
          var asks = el("g", {}, svg);
          [1040, 1130, 1220].forEach(function (y) {
            K.arrow(asks, [260, y], [820, y], "ln");
            K.txt(asks, 540, y - 14, "ANYTHING NEW?", "lab mid sm");
          });
          K.pop(tl, asks, C.asks - 0.15);
          var none = el("g", {}, svg);
          K.txt(none, 540, 1300, "NO · NO · NO", "lab-fg mid");
          K.pop(tl, none, C.empty - 0.2);
          K.popIn(tl, G.pill(svg, 540, 1420, "EVERY FEW SECONDS", { align: "mid", size: 28, h: 52, outline: true }), C.seconds - 0.12);
''')
FR["03-long"] = dict(note="Long polling: the server holds the request open until there's news, then replies.", body='''
          var e = RT.ends(svg);
          var rq = K.arrow(svg, [260, 1060], [820, 1060]);
          K.drawArrow(tl, rq, C.request - 0.2, 0.4);
          var hold = el("g", {}, svg);
          K.txt(hold, 540, 1150, "HELD OPEN", "lab-fg mid");
          var m = K.meter(hold, 300, 1185, 480, 0.02);
          K.pop(tl, hold, C.holds - 0.1);
          tl.fromTo(m.fill, { attr: { d: "M300 1185H310" } }, { attr: { d: "M300 1185H780" }, duration: 1.2, ease: "none", immediateRender: false }, K.at(C.open));
          var rp = K.arrow(svg, [820, 1290], [260, 1290]);
          K.drawArrow(tl, rp, C.replies - 0.25, 0.4);
          K.reveal(tl, G.pill(svg, 540, 1290, "NEWS", { align: "mid", size: 26, h: 46 }), C.news - 0.1);
''')
FR["04-sse"] = dict(note="Server-sent events: one open response, and the server streams updates down it.", body='''
          var e = RT.ends(svg);
          var pipe = el("g", {}, svg);
          el("rect", { x: 270, y: 1110, width: 540, height: 70, rx: 35, class: "card-fg" }, pipe);
          K.txt(pipe, 540, 1080, "ONE OPEN RESPONSE", "lab-fg mid sm");
          K.pop(tl, pipe, C.open - 0.15);
          [0, 0.45, 0.9].forEach(function (d) {
            var pk = K.packet(svg, 22);
            K.travel(tl, pk, [780, 1135], [300, 1135], C.streams + d, 0.7);
          });
          K.popIn(tl, G.pill(svg, 540, 1330, "SERVER → APP ONLY", { align: "mid", size: 28, h: 52, outline: true }), C.updates - 0.1);
''')
FR["05-ws"] = dict(note="WebSockets: one connection, both sides send anytime. Best for chat and games.", body='''
          var e = RT.ends(svg);
          var pipe = el("g", {}, svg);
          el("rect", { x: 270, y: 1110, width: 540, height: 70, rx: 35, class: "card-fg" }, pipe);
          K.txt(pipe, 540, 1080, "ONE CONNECTION", "lab-fg mid sm");
          K.pop(tl, pipe, C.connection - 0.15);
          [[0, 1], [0.35, -1], [0.8, 1], [1.1, -1]].forEach(function (d) {
            var pk = K.packet(svg, 22);
            var a = d[1] > 0 ? [780, 1135] : [300, 1135], b = d[1] > 0 ? [300, 1135] : [780, 1135];
            K.travel(tl, pk, a, b, C.both + d[0], 0.7);
          });
          K.popIn(tl, G.pill(svg, 540, 1330, "BEST FOR CHAT · GAMES", { align: "mid", size: 28, h: 52 }), C.chat - 0.12);
''')
FR["06-pick"] = dict(note="Pick the simplest that fits: one-way updates, SSE; two-way, WebSockets.", body='''
          var r1 = el("g", {}, svg);
          el("rect", { x: 140, y: 1012, width: 800, height: 100, rx: 14, class: "card-fg" }, r1);
          K.txt(r1, 180, 1072, "ONE-WAY UPDATES", "lab");
          K.txt(r1, 900, 1072, "SSE", "lab-fg end");
          K.pop(tl, r1, C.oneway - 0.15);
          var r2 = el("g", {}, svg);
          el("rect", { x: 140, y: 1152, width: 800, height: 100, rx: 14, class: "card-fg" }, r2);
          K.txt(r2, 180, 1212, "TWO-WAY", "lab");
          K.txt(r2, 900, 1212, "WEBSOCKETS", "lab-fg end");
          K.pop(tl, r2, C.twoway - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1380, "THE SIMPLEST THAT FITS", { align: "mid", size: 30, h: 54 }), C.fits - 0.12);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"chat": "chat", "message": "message", "instantly": "instantly", "four": "four",
                                  "push": "push"}, {}),
    ("f02-poll", "02-poll.html", {"polling": "polling", "asks": "asks", "seconds": "seconds", "answers": "answers",
                                  "empty": "empty"}, {}),
    ("f03-long", "03-long.html", {"long": "long", "polling": "polling", "holds": "holds", "request": "request",
                                  "open": "open", "news": "news", "replies": "replies"}, {}),
    ("f04-sse", "04-sse.html", {"events": "events", "open": "open", "response": "response", "streams": "streams",
                                "updates": "updates"}, {}),
    ("f05-ws", "05-ws.html", {"websockets": "websockets", "connection": "connection", "both": "both",
                              "anytime": "anytime", "chat": "chat", "games": "games"}, {}),
    ("f06-pick", "06-pick.html", {"pick": "pick", "fits": "fits", "oneway": "one-way", "sse": "sse",
                                  "twoway": "two-way", "websockets": "websockets"}, {}),
    ("f07-recap", "07-recap.html", {"ask": "ask", "wait": "wait", "stream": "stream", "talk": "talk",
                                    "ways": "ways"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "this", "follow": "follow",
                                    "n75": "seventy-five"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"chat", "instantly", "four", "push"},
    {"polling", "asks", "few", "seconds", "empty"},
    {"long", "polling", "holds", "open", "news"},
    {"server-sent", "events", "one", "open", "streams"},
    {"websockets", "one", "connection", "both", "anytime"},
    {"simplest", "one-way", "sse", "two-way", "websockets"},
    {"ask", "wait", "stream", "talk"},
    {"save", "follow", "part", "seventy-five"},
]

EPISODE = "74"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["POLL", "HOLD", "SSE", "SOCKET", "PICK"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["POLLING", "LONG POLLING", "SERVER-SENT EVENTS", "WEBSOCKETS", "WHICH ONE TO PICK"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("ask", 0), ("wait", 1), ("stream", 2), ("talk", 3)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["POLLING → ASK", "LONG POLLING → WAIT", "SSE → STREAM", "WEBSOCKETS → TALK"],
            ["ask", "wait", "stream", "talk"], "PICK THE SIMPLEST THAT FITS", "ways")
write_close(EP, 75, "seventy-five")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep74 templates written")
