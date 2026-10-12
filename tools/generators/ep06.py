import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css

EP = "sd06-token-bucket"

SCENE = r'''// Episode 06's picture: a user (or bot) on the left, the API on the right, and between them the
// rate limiter, drawn as a bucket of tokens. Each request that passes takes one token.
var TB = (function () {
  var el = G.el;
  var USER = [180, 1250], API = [860, 1262], TOP = [540, 1108];
  var SLOTS = [[495, 1368], [540, 1368], [585, 1368], [518, 1322], [562, 1322]];

  function seg(parent, a, b, cls) {
    return el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: cls || "ln-dim" }, parent);
  }
  function box(parent, ox, oy, s, cls) {
    var g = el("g", cls ? { class: cls } : {}, parent);
    G.wire(g, G.box(G.iso({ ox: ox, oy: oy, k: 1 }), [-s / 2, 0, -s / 2], [s, s, s]), { fill: true });
    return g;
  }
  function user(parent, label) {
    var g = el("g", {}, parent);
    el("rect", { x: USER[0] - 60, y: USER[1] - 48, width: 120, height: 96, rx: 14, class: "card-fg" }, g);
    el("circle", { cx: USER[0], cy: USER[1] - 12, r: 14, class: "usr-h" }, g);
    el("path", { d: "M" + (USER[0] - 24) + " " + (USER[1] + 30) + "Q" + USER[0] + " " + (USER[1] + 2) + " " + (USER[0] + 24) + " " + (USER[1] + 30), class: "usr-b" }, g);
    el("text", { x: USER[0], y: USER[1] + 86, class: "lab-fg mid" }, g).textContent = label || "USER";
    return g;
  }
  function api(parent) {
    var g = el("g", {}, parent);
    var ok = box(g, API[0], 1300, 86), dead = box(g, API[0], 1300, 86, "dead");
    dead.setAttribute("opacity", 0);
    el("text", { x: API[0], y: 1376, class: "lab-fg mid" }, g).textContent = "API";
    g.ok = ok; g.dead = dead;
    return g;
  }
  function bucket(parent) {
    var g = el("g", {}, parent);
    el("path", { d: "M428 1150L456 1392Q457 1404 470 1404H610Q623 1404 624 1392L652 1150", class: "bkt" }, g);
    el("path", { d: "M420 1150H660", class: "bkt-rim" }, g);
    return g;
  }
  function token(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", {}, g);
    el("circle", { r: 21, class: "tok" }, i);
    el("circle", { r: 12, class: "tok-in" }, i);
    return i;
  }
  function tokens(parent, n) {
    return SLOTS.slice(0, n).map(function (s) { return token(parent, s[0], s[1]); });
  }
  function packet(parent) {
    var g = el("g", { opacity: 0 }, parent);
    G.solid(g, G.box(G.iso({ ox: 0, oy: 10, k: 1 }), [-10, 0, -10], [20, 20, 20]));
    return g;
  }
  function travel(tl, parent, start, legs, t) {
    var p = packet(parent), at = t, from = start;
    tl.fromTo(p, { x: from[0], y: from[1], opacity: 0 }, { opacity: 1, duration: 0.06, immediateRender: false }, at);
    legs.forEach(function (leg) {
      tl.fromTo(p, { x: from[0], y: from[1] }, { x: leg[0][0], y: leg[0][1], duration: leg[1], ease: "power1.inOut", immediateRender: false }, at);
      at += leg[1]; from = leg[0];
    });
    tl.fromTo(p, { opacity: 1 }, { opacity: 0, duration: 0.08, immediateRender: false }, at - 0.04);
    return at;
  }
  // a request that passes: user -> over the bucket -> API
  function pass(tl, parent, t) {
    return travel(tl, parent, [USER[0] + 64, USER[1]], [[TOP, 0.22], [[API[0] - 50, API[1]], 0.26]], t);
  }
  // a request that is turned away at the bucket
  function bounce(tl, parent, t) {
    return travel(tl, parent, [USER[0] + 64, USER[1]], [[TOP, 0.25], [[USER[0] + 64, USER[1]], 0.3]], t);
  }
  function spend(tl, tok, t) {
    tl.fromTo(tok, { opacity: 1, y: 0 }, { opacity: 0, y: -40, duration: 0.25, ease: "power2.in", immediateRender: false }, t);
  }
  function fill(tl, tok, t) {
    tl.fromTo(tok, { opacity: 0, y: -160 }, { opacity: 1, y: 0, duration: 0.45, ease: "bounce.out", immediateRender: false }, t);
  }
  function cross(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", { opacity: 0 }, g);
    el("circle", { r: 16, class: "x-c" }, i);
    el("path", { d: "M-6 -6L6 6M6 -6L-6 6", class: "x-m" }, i);
    return i;
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, t);
  }
  return { seg: seg, box: box, user: user, api: api, bucket: bucket, token: token, tokens: tokens, packet: packet,
    travel: travel, pass: pass, bounce: bounce, spend: spend, fill: fill, cross: cross, pop: pop,
    USER: USER, API: API, TOP: TOP, SLOTS: SLOTS };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): a bot floods the API with a thousand requests a second.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          TB.seg(lines, [244, 1250], [810, 1262], "ln");
          TB.user(top, "BOT");
          var a = TB.api(top);
          var rate = G.pill(svg, 527, 1160, "1,000 REQUESTS / SECOND", { align: "mid", size: 28 });
          // a dense stream that is already flowing at frame 1 (frame 1 is the cover)
          var K = 9, X0 = 250, X1 = 800, ps = [];
          for (var i = 0; i < K; i++) { var p = TB.packet(req); p.setAttribute("opacity", 1); ps.push(p); }
          var S = { p: 0 };
          function draw() {
            for (var i = 0; i < K; i++) {
              var f = ((i / K) + S.p) % 1, x = X0 + f * (X1 - X0), y = 1250 + f * 12;
              ps[i].setAttribute("transform", "translate(" + x.toFixed(1) + " " + y.toFixed(1) + ")");
            }
          }
          draw();
          tl.fromTo(S, { p: 0 }, { p: C.dur * 0.9, duration: C.dur, ease: "none", onUpdate: draw }, 0);
          G.punches(tl, svg, []);
          tl.fromTo(rate, { scale: 1, transformOrigin: "50% 50%" }, { scale: 1.1, duration: 0.15, ease: "power2.out", immediateRender: false }, C.thousand);
          tl.fromTo(rate, { scale: 1.1, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, C.thousand + 0.15);
          tl.fromTo(a.ok, { opacity: 1 }, { opacity: 0, duration: 0.3, immediateRender: false }, C.survive - 0.05);
          tl.fromTo(a.dead, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.survive - 0.05);
''')
FR["02-limit"] = dict(note="A rate limiter sits in front of the API and caps how many requests each user gets.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          TB.seg(lines, [244, 1250], [470, 1180], "ln");
          TB.seg(lines, [610, 1180], [810, 1262], "ln");
          TB.user(top, "USER");
          TB.api(top);
          var gate = el("g", {}, top);
          el("rect", { x: 470, y: 1100, width: 140, height: 160, rx: 12, class: "card-fg" }, gate);
          el("path", { d: "M500 1150H580M500 1180H580M500 1210H580", class: "ln" }, gate);
          el("text", { x: 540, y: 1300, class: "lab-fg mid" }, gate).textContent = "RATE LIMITER";
          tl.fromTo(gate, { opacity: 0, y: -20 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, C.limiter - 0.25);
          var cap = G.pill(svg, 540, 1060, "A LIMIT PER USER", { align: "mid", size: 26 });
          TB.pop(tl, cap, C.caps - 0.05);
          [0, 1, 2].forEach(function (k) {
            TB.travel(tl, req, [244, 1250], [[[540, 1180], 0.25], [[810, 1262], 0.25]], C.caps + 0.1 + k * 0.32);
          });
          TB.travel(tl, req, [244, 1250], [[[470, 1180], 0.22]], C.user - 0.1);
          var no = TB.cross(svg, 445, 1150);
          tl.fromTo(no, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.user + 0.12);
''')
FR["03-bucket"] = dict(note="The classic design: a token bucket, one per user.", body='''
          var top = el("g", {}, svg);
          var b = TB.bucket(top);
          var toks = TB.tokens(top, 5);
          var lab = el("text", { x: 540, y: 1450, class: "lab-fg mid" }, top);
          lab.textContent = "TOKEN BUCKET";
          tl.fromTo([b, lab], { opacity: 0 }, { opacity: 1, duration: 0.4 }, C.token - 0.2);
          toks.forEach(function (t, k) { TB.fill(tl, t, C.tokens - 0.3 + k * 0.12); });
          var per = G.pill(svg, 540, 1060, "ONE BUCKET PER USER", { align: "mid", size: 26 });
          TB.pop(tl, per, C.every - 0.05);
''')
FR["04-spend"] = dict(note="Each request spends a token; when the bucket is empty, the request gets a 429.", body='''
          var top = el("g", {}, svg), req = el("g", {}, svg);
          TB.user(top, "USER");
          TB.api(top);
          TB.bucket(top);
          var toks = TB.tokens(top, 5);
          var t0 = C.request - 0.2, span = Math.max(0.3, (C.empty - t0) / 5);
          toks.slice().reverse().forEach(function (tok, k) {
            var t = t0 + k * span;
            TB.pass(tl, req, t);
            TB.spend(tl, tok, t + 0.2);
          });
          var empty = G.pill(svg, 540, 1060, "EMPTY", { align: "mid", size: 26, outline: true });
          TB.pop(tl, empty, C.empty - 0.05);
          TB.bounce(tl, req, C.rejected - 0.3);
          var no = TB.cross(svg, 540, 1180);
          tl.fromTo(no, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.rejected - 0.05);
          var code = G.pill(svg, 540, 1478, "429 · TOO MANY REQUESTS", { align: "mid", size: 28 });
          TB.pop(tl, code, C.r429 - 0.1);
''')
FR["05-refill"] = dict(note="Tokens drip back in at a steady rate.", body='''
          var top = el("g", {}, svg);
          TB.bucket(top);
          var toks = TB.tokens(top, 4);
          toks.forEach(function (t) { t.setAttribute("opacity", 0); });
          var step = Math.max(0.6, (C.second_e - C.drip) / 4);
          toks.forEach(function (t, k) { TB.fill(tl, t, C.drip - 0.1 + k * step); });
          var rate = G.pill(svg, 540, 1478, "+1 TOKEN EVERY SECOND", { align: "mid", size: 28 });
          TB.pop(tl, rate, C.one - 0.1);
          var steady = G.pill(svg, 540, 1060, "STEADY REFILL", { align: "mid", size: 26, outline: true });
          TB.pop(tl, steady, C.steady - 0.05);
''')
FR["06-burst"] = dict(note="Spare tokens let short bursts through, but the average stays capped.", body='''
          var top = el("g", {}, svg), req = el("g", {}, svg);
          TB.user(top, "USER");
          TB.api(top);
          TB.bucket(top);
          var toks = TB.tokens(top, 5);
          var spare = G.pill(svg, 540, 1060, "5 SPARE TOKENS", { align: "mid", size: 26, outline: true });
          TB.pop(tl, spare, C.spare - 0.05);
          // a burst: four requests back to back, all fine
          toks.slice(1).reverse().forEach(function (tok, k) {
            var t = C.bursts - 0.2 + k * 0.17;
            TB.pass(tl, req, t);
            TB.spend(tl, tok, t + 0.2);
          });
          var ok = G.pill(svg, 540, 1478, "SHORT BURSTS: FINE", { align: "mid", size: 28 });
          TB.pop(tl, ok, C.fine - 0.1);
          // then the pace drops to the refill rate
          tl.fromTo(ok, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, C.average - 0.15);
          var avg = G.pill(svg, 540, 1478, "AVERAGE: CAPPED", { align: "mid", size: 28 });
          TB.pop(tl, avg, C.average);
          TB.pass(tl, req, C.capped - 0.3);
          TB.spend(tl, toks[0], C.capped - 0.1);
''')

CSS = '''
.bkt { fill: #0b0b0b; stroke: #c9c9c7; stroke-width: 3; stroke-linejoin: round; }
.bkt-rim { stroke: #f2f2f0; stroke-width: 4; stroke-linecap: round; fill: none; }
.tok { fill: #f2f2f0; }
.tok-in { fill: none; stroke: #050505; stroke-width: 3; }
.usr-h { fill: none; stroke: #f2f2f0; stroke-width: 3; }
.usr-b { fill: none; stroke: #f2f2f0; stroke-width: 3; stroke-linecap: round; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"bot": "bot", "thousand": "thousand", "second": "second", "api": "api",
                                  "survive": "survive"}, {}),
    ("f02-limit", "02-limit.html", {"rate": "rate", "limiter": "limiter", "caps": "caps", "each": "each",
                                    "user": "user"}, {}),
    ("f03-bucket", "03-bucket.html", {"classic": "classic", "token": "token", "bucket": "bucket", "every": "every",
                                      "tokens": "tokens"}, {}),
    ("f04-spend", "04-spend.html", {"request": "request", "spends": "spends", "token": "token", "empty": "empty",
                                    "rejected": "rejected", "r429": "429", "many": "many"}, {}),
    ("f05-refill", "05-refill.html", {"tokens": "tokens", "drip": "drip", "steady": "steady", "one": "one",
                                      "second": "second"}, {}),
    ("f06-burst", "06-burst.html", {"spare": "spare", "bursts": "bursts", "fine": "fine", "average": "average",
                                    "capped": "capped"}, {}),
    ("f07-recap", "07-recap.html", {"bucket": "bucket", "tokens": "tokens", "refill": "refill", "r429": "429",
                                    "standing": "standing"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow", "seven": "seven"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"bot", "thousand", "api", "survive"},
    {"rate", "limiter", "caps", "user"},
    {"token", "bucket", "tokens"},
    {"spends", "token", "empty", "rejected", "429"},
    {"tokens", "drip", "steady", "rate"},
    {"spare", "bursts", "fine", "average", "capped"},
    {"bucket", "tokens", "refill", "429", "standing"},
    {"save", "follow", "part", "seven"},
]

EPISODE = "06"
STAGES = ["LIMIT", "BUCKET", "SPEND", "REFILL", "BURST"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
# Step tag per frame (the recap and close share one).
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(STAGES)] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("bucket", 1), ("tokens", 2), ("refill", 3)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["BUCKET", "TOKENS", "REFILL", "429"], ["bucket", "tokens", "refill", "r429"],
            "HOW APIS STAY STANDING", "standing")
write_close(EP, 7, "seven")
configure_build(EP, CONFIG)
add_css(EP, CSS)
print("ep06 templates written")
