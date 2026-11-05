import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd30-get-post"

SCENE = KIT + r'''// Episode 30's picture: GET reads, POST changes (RFC 9110: GET is safe and idempotent, POST is neither).
// A crawler is a wireframe cube; a "delete" link is a white button whose request line reads GET.
var GP = (function () {
  var el = G.el;
  // a button: white card with dark text, its request line underneath
  function button(parent, cx, cy, label, req) {
    var g = el("g", {}, parent);
    el("rect", { x: cx - 120, y: cy - 38, width: 240, height: 76, rx: 12, class: "pill" }, g);
    var t = K.txt(g, cx, cy + 11, label, "pill-t mid");
    t.setAttribute("style", "font-size:32px");
    if (req) K.txt(g, cx, cy + 86, req, "k-code-d mid", 28);
    return g;
  }
  return { button: button };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): a delete link that uses GET, and a crawler that follows every link.", body='''
          var page = el("g", {}, svg);
          K.card(page, 330, 1180, 400, 280, null, { lit: true });
          K.txt(page, 330, 1100, "YOUR SITE", "lab mid sm");
          var btn = GP.button(page, 330, 1180, "DELETE", "GET /posts/7/delete");
          var bot = K.server(svg, 820, 1160, 90, "CRAWLER");
          var a = K.arrow(svg, [740, 1180], [560, 1180]);
          var wipe = G.pill(svg, 540, 1450, "IT FOLLOWS EVERY LINK", { align: "mid", size: 30, h: 54 });
          K.punch(tl, btn, C.link - 0.05, 1.06);
          K.punch(tl, bot, C.crawler - 0.05, 1.06);
          K.punch(tl, wipe, C.wipe - 0.05, 1.06);
''')
FR["02-get"] = dict(note="GET asks for something. It's meant to be safe: it reads, and changes nothing.", body='''
          var lines = el("g", {}, svg), mv = el("g", {}, svg);
          K.browser(svg, 230, 1170, 220, 160, "BROWSER");
          K.server(svg, 850, 1160, 96, "SERVER");
          var ask = K.txt(svg, 540, 1140, "GET /photos/7 →", "k-code mid", 28);
          K.reveal(tl, ask, C.asks - 0.2);
          K.travel(tl, K.packet(mv), [350, 1170], [770, 1170], C.asks - 0.1, 0.6);
          K.pop(tl, G.pill(svg, 540, 1350, "SAFE: IT ONLY READS", { align: "mid", size: 26, h: 46, outline: true }), C.safe - 0.15);
          K.pop(tl, G.pill(svg, 540, 1440, "CHANGES NOTHING", { align: "mid", size: 30, h: 54 }), C.nothing - 0.15);
''')
FR["03-post"] = dict(note="POST sends something for the server to act on: a form, a payment, a new comment.", body='''
          var srv = K.server(svg, 540, 1140, 90, "SERVER ACTS");
          K.pop(tl, G.pill(svg, 540, 1020, "POST", { align: "mid", size: 30, h: 50 }), C.post - 0.15);
          [[C.form, "FORM", 270], [C.payment, "PAYMENT", 540], [C.comment, "NEW COMMENT", 810]].forEach(function (r) {
            var g = el("g", {}, svg);
            K.page(g, r[2], 1350, { w: 90, h: 110, lit: true });
            K.txt(g, r[2], 1452, r[1], "lab-fg mid sm");
            K.pop(tl, g, r[0] - 0.15);
          });
          K.light(tl, srv, C.act - 0.1);
''')
FR["04-repeat"] = dict(note="Because GET is safe, browsers, caches and crawlers send it freely, even repeating it.", body='''
          var b = el("g", {}, svg), c = el("g", {}, svg), w = el("g", {}, svg);
          K.browser(b, 250, 1160, 200, 140, "BROWSERS");
          K.db(c, 540, 1110, 64, 90, "CACHES", false);
          K.server(w, 830, 1150, 84, "CRAWLERS");
          K.pop(tl, b, C.browsers - 0.15);
          K.pop(tl, c, C.caches - 0.15);
          K.pop(tl, w, C.crawlers - 0.15);
          K.pop(tl, G.pill(svg, 540, 1440, "GET, GET, GET: REPEATED FREELY", { align: "mid", size: 26, h: 46, outline: true }), C.repeating - 0.15);
''')
FR["05-trap"] = dict(note="So a delete button built as a GET link? Any crawler that finds it can press it.", body='''
          var btn = GP.button(svg, 300, 1150, "DELETE", "GET /posts/7/delete");
          K.punch(tl, btn, C.get - 0.05, 1.06);
          var bot = el("g", {}, svg);
          K.server(bot, 820, 1140, 90, "CRAWLER");
          var a = K.arrow(svg, [740, 1150], [450, 1150]);
          K.pop(tl, bot, C.crawler - 0.15);
          K.drawArrow(tl, a, C.finds - 0.1, 0.4);
          var gone = el("g", {}, svg);
          K.cross(gone, 300, 1340, 24);
          K.txt(gone, 300, 1410, "POST 7 DELETED", "lab-fg mid");
          K.popIn(tl, gone, C.press - 0.1);
''')
FR["06-url"] = dict(note="GET also puts its data in the URL, which lands in logs and history.", body='''
          var bar = el("g", {}, svg);
          el("rect", { x: 150, y: 1040, width: 780, height: 80, rx: 40, class: "card-fg" }, bar);
          K.txt(bar, 190, 1092, "example.com/?email=ana@example.com", "k-code");
          K.punch(tl, bar, C.url - 0.05, 1.03);
          var logs = el("g", {}, svg), hist = el("g", {}, svg);
          K.sheet(logs, 150, 1200, 370, [{ t: "SERVER LOGS", c: "lab-fg" }, { t: "?email=ana@...", c: "k-code-d" }], { lh: 56 });
          K.sheet(hist, 560, 1200, 370, [{ t: "HISTORY", c: "lab-fg" }, { t: "?email=ana@...", c: "k-code-d" }], { lh: 56 });
          K.pop(tl, logs, C.logs - 0.15);
          K.pop(tl, hist, C.history - 0.15);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"delete": "delete", "link": "link", "get": "get", "crawler": "crawler",
                                  "wipe": "wipe", "data": "data"}, {}),
    ("f02-get", "02-get.html", {"get": "get", "asks": "asks", "safe": "safe", "reads": "reads",
                                "nothing": "nothing"}, {}),
    ("f03-post", "03-post.html", {"post": "post", "sends": "sends", "server": "server", "act": "act", "form": "form",
                                  "payment": "payment", "comment": "comment"}, {}),
    ("f04-repeat", "04-repeat.html", {"get": "get", "safe": "safe", "browsers": "browsers", "caches": "caches",
                                      "crawlers": "crawlers", "freely": "freely", "repeating": "repeating"}, {}),
    ("f05-trap", "05-trap.html", {"delete": "delete", "button": "button", "get": "get", "link": "link",
                                  "crawler": "crawler", "finds": "finds", "press": "press"}, {}),
    ("f06-url", "06-url.html", {"data": "data", "url": "url", "logs": "logs", "history": "history"}, {}),
    ("f07-recap", "07-recap.html", {"reads": "reads", "changes": "changes", "never": "never", "link": "link"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n31": "thirty-one"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"delete", "link", "get", "crawler", "wipe", "data"},
    {"get", "safe", "reads", "nothing"},
    {"post", "form", "payment", "comment"},
    {"safe", "browsers", "caches", "crawlers", "repeating"},
    {"delete", "get", "link", "crawler", "press"},
    {"url", "logs", "history"},
    {"get", "reads", "post", "changes", "never", "link"},
    {"save", "follow", "part", "thirty-one"},
]

EPISODE = "30"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["GET", "POST", "SAFE", "TRAP", "URL"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["GET READS", "POST ACTS", "SAFE TO REPEAT", "THE DELETE LINK", "DATA IN THE URL"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("reads", 0), ("changes", 1)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["GET READS", "POST CHANGES"], ["reads", "changes"], "A LINK NEVER CHANGES DATA", "never")
write_close(EP, 31, "thirty-one")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep30 templates written")
