import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd29-http-message"

SCENE = KIT + r'''// Episode 29's picture: an HTTP message as a card of monospace lines (RFC 9110 parts), built up one part per step.
// Request: method + path, headers, body. Response: status code, headers, body. Example values only.
var HT = (function () {
  var el = G.el;
  // a side label with a short tick pointing at a row
  function tag(parent, x, y, text) {
    var g = el("g", {}, parent);
    el("path", { d: "M" + (x - 34) + " " + (y - 10) + "H" + (x - 12), class: "ln-fg" }, g);
    K.txt(g, x, y, text, "lab-fg");
    return g;
  }
  return { tag: tag };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): every request your browser sends is made of only four parts.", body='''
          var b = K.browser(svg, 230, 1170, 230, 170, "BROWSER");
          var a = K.arrow(svg, [360, 1170], [430, 1170]);
          var req = K.sheet(svg, 460, 1040, 480, [{ t: "1  ??????" }, { t: "2  ??????" }, { t: "3  ??????" }, { t: "4  ??????" }], { lh: 56 });
          K.txt(svg, 700, 1352, "REQUEST", "lab mid");
          var four = G.pill(svg, 540, 1450, "ONLY FOUR PARTS", { align: "mid", size: 30, h: 54 });
          K.punch(tl, req, C.four - 0.05, 1.03);
          K.punch(tl, four, C.parts - 0.05, 1.06);
          K.punch(tl, b, C.browser - 0.05, 1.05);
''')
FR["02-method"] = dict(note="First, a method and a path: GET, and which page you want.", body='''
          // one line: GET spans x 230-288, /photos 308-445 (Geist Mono 32px)
          var req = K.sheet(svg, 200, 1060, 680, [{ t: "GET /photos" }]);
          var m = el("g", {}, svg), p = el("g", {}, svg);
          K.seg(m, [259, 1166], [259, 1226], "ln-fg");
          K.txt(m, 259, 1262, "METHOD", "lab-fg mid");
          K.seg(p, [376, 1166], [376, 1226], "ln-fg");
          K.txt(p, 376, 1262, "PATH", "lab-fg mid");
          K.pop(tl, m, C.method - 0.1);
          K.pop(tl, p, C.path - 0.1);
          K.punch(tl, req.rows[0], C.get - 0.05, 1.08);
          K.pop(tl, G.pill(svg, 540, 1420, "WHICH PAGE YOU WANT", { align: "mid", size: 26, h: 46, outline: true }), C.page - 0.15);
''')
FR["03-headers"] = dict(note="Then headers: extra details, like which site it's for, what formats you accept, and your cookies.", body='''
          var req = K.sheet(svg, 180, 1030, 720, [{ t: "GET /photos", c: "k-code-d" }, { t: "Host: example.com" },
            { t: "Accept: text/html" }, { t: "Cookie: session=42" }], { lh: 60 });
          var h = G.pill(svg, 540, 1360, "HEADERS = EXTRA DETAILS", { align: "mid", size: 26, h: 46, outline: true });
          K.pop(tl, h, C.headers - 0.1);
          [C.site, C.formats, C.cookies].forEach(function (t, k) { K.pop(tl, req.rows[k + 1], t - 0.15); });
''')
FR["04-body"] = dict(note="Last, a body, but only when you're sending something, like a form, with POST.", body='''
          var req = K.sheet(svg, 180, 1030, 720, [{ t: "POST /signup" }, { t: "Host: example.com", c: "k-code-d" },
            { t: " " }, { t: "name=ana&city=pune" }], { lh: 56 });
          var body = HT.tag(svg, 700, 1250, "BODY");
          K.pop(tl, req.rows[3], C.body - 0.1);
          K.pop(tl, body, C.body);
          K.pop(tl, G.pill(svg, 540, 1360, "ONLY WHEN SENDING, LIKE A FORM", { align: "mid", size: 26, h: 46, outline: true }), C.form - 0.15);
          K.punch(tl, req.rows[0], C.post - 0.05, 1.08);
''')
FR["05-status"] = dict(note="The response starts with a status code. Two hundred means OK. Four oh four, not found.", body='''
          K.txt(svg, 540, 1060, "RESPONSE", "lab-fg mid");
          var ok = el("g", {}, svg);
          K.card(ok, 540, 1150, 620, 96, null, { lit: true });
          K.txt(ok, 540, 1164, "200 OK", "k-code mid", 40);
          var nf = el("g", {}, svg);
          K.card(nf, 540, 1290, 620, 96, null, {});
          K.txt(nf, 540, 1304, "404 Not Found", "k-code-d mid", 40);
          var s = G.pill(svg, 540, 1420, "STATUS CODE FIRST", { align: "mid", size: 26, h: 46, outline: true });
          K.pop(tl, s, C.status - 0.15);
          K.pop(tl, ok, C.two - 0.12);
          K.pop(tl, nf, C.four - 0.12);
''')
FR["06-reply"] = dict(note="Then its own headers, like how long to cache it, and the body: the page, or some JSON.", body='''
          var res = K.sheet(svg, 160, 1030, 760, [{ t: "200 OK", c: "k-code-d" }, { t: "Cache-Control: max-age=3600" },
            { t: " " }, { t: "<html> ... </html>" }], { lh: 56 });
          K.pop(tl, res.rows[1], C.cache - 0.15);
          K.pop(tl, res.rows[3], C.page - 0.15);
          var alt = G.pill(svg, 540, 1360, "OR SOME JSON: {\\"id\\": 42}", { align: "mid", size: 26, h: 46, outline: true });
          K.pop(tl, alt, C.json - 0.15);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"only": "only", "four": "four", "parts": "parts", "request": "request",
                                  "browser": "browser", "here": "here"}, {}),
    ("f02-method", "02-method.html", {"firstw": "first", "method": "method", "path": "path", "get": "get",
                                      "page": "page"}, {}),
    ("f03-headers", "03-headers.html", {"headers": "headers", "details": "details", "site": "site",
                                        "formats": "formats", "cookies": "cookies"}, {}),
    ("f04-body", "04-body.html", {"lastw": "last", "body": "body", "sending": "sending", "form": "form",
                                  "post": "post"}, {}),
    ("f05-status", "05-status.html", {"response": "response", "status": "status", "code": "code", "two": "two",
                                      "ok": "ok", "four": "four", "found": "found"}, {}),
    ("f06-reply", "06-reply.html", {"headers": "headers", "cache": "cache", "body": "body", "page": "page",
                                    "json": "json"}, {}),
    ("f07-recap", "07-recap.html", {"method": "method", "status": "status", "every": "every", "shape": "shape"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n30": "thirty"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"four", "parts", "request", "browser"},
    {"method", "path", "get", "page"},
    {"headers", "site", "formats", "cookies"},
    {"body", "sending", "form", "post"},
    {"response", "status", "code", "ok", "found"},
    {"headers", "cache", "body", "page", "json"},
    {"method", "path", "headers", "body", "status", "shape"},
    {"save", "follow", "part", "thirty"},
]

EPISODE = "29"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["METHOD", "HEADER", "BODY", "STATUS", "REPLY"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["METHOD + PATH", "HEADERS", "BODY", "STATUS CODE", "HEADERS + BODY"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("method", 0), ("status", 3)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["REQUEST: 4 PARTS", "RESPONSE: 3 PARTS"], ["method", "status"], "EVERY HTTP CALL HAS THIS SHAPE", "every")
write_close(EP, 30, "thirty")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep29 templates written")
