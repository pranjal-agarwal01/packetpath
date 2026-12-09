import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd78-rest-graphql"

# REST (one URL per resource, server-defined response shapes) against GraphQL (one endpoint, the client's query
# names the fields, the response mirrors it), per graphql.org. URLs, IDs and fields on screen are made-up examples.
SCENE = KIT + r'''// Episode 78's picture: a phone, request arrows, and monospace cards for URLs, queries and responses.
var RG = (function () {
  var el = G.el;
  // a column of n short request arrows from x0 to x1, spread around cy
  function calls(parent, x0, x1, cy, n, gap) {
    var g = el("g", {}, parent);
    for (var i = 0; i < n; i++) {
      var y = cy + (i - (n - 1) / 2) * gap;
      K.arrow(g, [x0, y], [x1, y]);
    }
    return g;
  }
  return { calls: calls };
})();
'''

SIMP = '''K.txt(svg, 930, 1478, "SIMPLIFIED", "lab end sm");'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): the home screen needs data from five places; REST makes five calls, GraphQL makes one.", body='''
          var ph = K.phone(svg, 200, 1220, "HOME SCREEN", 1.1);
          var r = el("g", {}, svg);
          RG.calls(r, 300, 520, 1130, 5, 26);
          K.txt(r, 560, 1140, "REST: 5 CALLS", "lab-fg");
          var q = el("g", {}, svg);
          RG.calls(q, 300, 520, 1300, 1, 30);
          K.txt(q, 560, 1310, "GRAPHQL: 1 CALL", "lab-fg");
          K.punch(tl, r, C.rest - 0.05, 1.04);
          K.punch(tl, q, C.graphql - 0.05, 1.06);
''')
FR["02-urls"] = dict(note="REST gives each resource its own URL: users, posts, comments.", body='''
          K.reveal(tl, K.txt(svg, 540, 1060, "ONE URL PER RESOURCE", "lab-fg mid"), C.resource - 0.2);
          [[C.users, "GET /users/7"], [C.posts, "GET /users/7/posts"], [C.comments, "GET /posts/42/comments"]].forEach(function (r, k) {
            var g = el("g", {}, svg), y = 1170 + k * 110;
            el("rect", { x: 170, y: y - 40, width: 740, height: 80, rx: 12, class: "card-fg" }, g);
            K.txt(g, 200, y + 11, r[1], "k-code");
            K.pop(tl, g, r[0] - 0.15);
          });
''')
FR["03-shape"] = dict(note="Each returns a fixed shape: often too much, or too little.", body='''
          var s = K.sheet(svg, 170, 1020, 460, [{ t: "{ id: 7,", c: "k-code" }, { t: "  name: \\"Asha\\",", c: "k-code" },
            { t: "  bio: …,", c: "k-code-d" }, { t: "  joined: …,", c: "k-code-d" }, { t: "  settings: … }", c: "k-code-d" }], { lh: 48 });
          K.pop(tl, s, C.fixed - 0.25);
          K.popIn(tl, G.pill(svg, 790, 1140, "TOO MUCH", { align: "mid", size: 28, h: 50, outline: true }), C.much - 0.12);
          var miss = el("g", {}, svg);
          K.qmark(miss, 790, 1330, 26);
          K.txt(miss, 790, 1410, "NO POSTS: CALL AGAIN", "lab-fg mid sm");
          K.pop(tl, miss, C.little - 0.2);
''')
FR["04-query"] = dict(note="GraphQL has one endpoint. You ask for exactly the fields you want.", body='''
          var ep = G.pill(svg, 540, 1050, "POST /graphql", { align: "mid", size: 30, h: 54 });
          K.pop(tl, ep, C.endpoint - 0.2);
          var q = K.sheet(svg, 220, 1130, 640, [{ t: "{ user(id: 7) {", c: "k-code-d" }, { t: "    name", c: "k-code" },
            { t: "    posts { title }", c: "k-code" }, { t: "} }", c: "k-code-d" }], { lh: 52 });
          K.pop(tl, q, C.ask - 0.25);
          K.reveal(tl, K.txt(svg, 540, 1440, "ONLY THE FIELDS YOU NAME", "lab-fg mid"), C.fields - 0.15);
''')
FR["05-reply"] = dict(note="The server returns that shape, nothing extra, in one round trip.", body='''
          var r = K.sheet(svg, 220, 1020, 640, [{ t: "{ user: {", c: "k-code-d" }, { t: "    name: \\"Asha\\",", c: "k-code" },
            { t: "    posts: [ … ]", c: "k-code" }, { t: "} }", c: "k-code-d" }], { lh: 52 });
          K.pop(tl, r, C.returns - 0.25);
          K.popIn(tl, G.pill(svg, 540, 1330, "NOTHING EXTRA", { align: "mid", size: 28, h: 50, outline: true }), C.nothing - 0.12);
          K.popIn(tl, G.pill(svg, 540, 1430, "ONE ROUND TRIP", { align: "mid", size: 30, h: 54 }), C.round - 0.12);
''')
FR["06-cost"] = dict(note="The cost: caching gets harder, and one heavy query can hurt.", body='''
          var a = el("g", {}, svg);
          el("rect", { x: 170, y: 1060, width: 740, height: 110, rx: 14, class: "card-fg" }, a);
          K.txt(a, 210, 1108, "CACHING GETS HARDER", "lab-fg");
          K.txt(a, 210, 1146, "NO ONE URL PER RESOURCE TO CACHE", "lab sm");
          K.pop(tl, a, C.caching - 0.2);
          var b = el("g", {}, svg);
          el("rect", { x: 170, y: 1220, width: 740, height: 110, rx: 14, class: "card-fg" }, b);
          K.txt(b, 210, 1268, "ONE HEAVY QUERY", "lab-fg");
          var m = K.meter(b, 210, 1300, 400, 0.95);
          K.txt(b, 640, 1310, "SERVER LOAD", "lab sm");
          K.pop(tl, b, C.heavy - 0.2);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"home": "home", "five": "five", "rest": "rest", "graphql": "graphql", "one": "one"}, {}),
    ("f02-urls", "02-urls.html", {"rest": "rest", "resource": "resource", "url": "url", "users": "users",
                                  "posts": "posts", "comments": "comments"}, {}),
    ("f03-shape", "03-shape.html", {"fixed": "fixed", "shape": "shape", "much": "much", "little": "little"}, {}),
    ("f04-query", "04-query.html", {"graphql": "graphql", "endpoint": "endpoint", "ask": "ask", "exactly": "exactly",
                                    "fields": "fields"}, {}),
    ("f05-reply", "05-reply.html", {"server": "server", "returns": "returns", "shape": "shape", "nothing": "nothing",
                                    "extra": "extra", "round": "round", "trip": "trip"}, {}),
    ("f06-cost", "06-cost.html", {"cost": "cost", "caching": "caching", "harder": "harder", "heavy": "heavy",
                                  "query": "query", "hurt": "hurt"}, {}),
    ("f07-recap", "07-recap.html", {"rest": "rest", "simple": "simple", "graphql": "graphql", "precise": "precise"},
     {"pillc": ("precise", 0.45)}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "this", "follow": "follow", "n79": "seventy-nine"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"five", "rest", "calls", "graphql", "one"},
    {"rest", "resource", "url"},
    {"fixed", "shape", "much", "little"},
    {"graphql", "one", "endpoint", "exactly", "fields"},
    {"shape", "nothing", "extra", "round", "trip"},
    {"cost", "caching", "harder", "heavy", "query"},
    {"rest", "simple", "graphql", "precise"},
    {"save", "follow", "part", "seventy-nine"},
]

EPISODE = "78"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["URLS", "SHAPE", "QUERY", "REPLY", "COST"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["REST: ONE URL PER RESOURCE", "FIXED SHAPES", "GRAPHQL: ONE ENDPOINT", "EXACTLY THAT SHAPE", "THE COST"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("simple", 0), ("precise", 2)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["REST IS SIMPLE", "GRAPHQL IS PRECISE"], ["simple", "precise"],
            "PICK WHAT YOUR CLIENTS NEED", "pillc")
write_close(EP, 79, "seventy-nine")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep78 templates written")
