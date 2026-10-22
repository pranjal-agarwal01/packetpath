import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css

EP = "sd11-url-shortener"

ALPHABET = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
COUNTER = 200_000_000_000  # an example counter value; its base-62 code is shown everywhere in the episode


def base62(n):
    s = ""
    while n:
        n, r = divmod(n, 62)
        s = ALPHABET[r] + s
    return s or "0"


CODE = base62(COUNTER)
assert len(CODE) == 7, CODE

SCENE = r'''// Episode 11's pictures: a long link, the shortener service, the 7-character code (a counter written in
// base 62), the key-value row that stores it, the redirect, and the cache in front of the store.
var US = (function () {
  var el = G.el;
  var CODE = "__CODE__", COUNTER = "__COUNTER__";
  var LONG = "example.com/blog/2026/how-we-scaled-our-a…", LONG_S = "example.com/blog/2026/how…";

  function txt(parent, x, y, s, cls, o) {
    o = o || {};
    var t = el("text", { x: x, y: y, class: cls + (o.mid ? " mid" : "") }, parent);
    if (o.size) t.setAttribute("style", "font-size:" + o.size + "px");
    t.textContent = s;
    return t;
  }
  // a rounded card with one line of mono text (centred, or left-aligned with o.start)
  function card(parent, cx, cy, w, h, s, o) {
    o = o || {};
    var g = el("g", {}, parent), size = o.size || 30;
    el("rect", { x: cx - w / 2, y: cy - h / 2, width: w, height: h, rx: o.rx || 12, class: o.cls || "card-fg" }, g);
    g.t = txt(g, o.start ? cx - w / 2 + 22 : cx, cy + size * 0.36, s, o.tcls || "mono-fg", { size: size, mid: !o.start });
    return g;
  }
  function seg(parent, a, b, cls) {
    return el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: cls || "ln-dim" }, parent);
  }
  function arrow(parent, a, b, cls) {
    var g = el("g", {}, parent);
    seg(g, a, b, cls || "ln");
    G.arrowHead(g, b[0], b[1], Math.atan2(b[1] - a[1], b[0] - a[0]), cls || "ln");
    return g;
  }
  function box(parent, ox, oy, s, cls) {
    var g = el("g", cls ? { class: cls } : {}, parent);
    G.wire(g, G.box(G.iso({ ox: ox, oy: oy, k: 1 }), [-s / 2, 0, -s / 2], [s, s, s]), { fill: true });
    return g;
  }
  function service(parent, x, y, label) {
    var g = el("g", {}, parent);
    box(g, x, y, 90);
    txt(g, x, y + 76, label || "SHORTENER", "lab-fg", { mid: true });
    return g;
  }
  // a database cylinder: top ellipse at y, body height h
  function cyl(parent, cx, y, rx, ry, h, label) {
    var g = el("g", {}, parent);
    el("path", { d: "M" + (cx - rx) + " " + y + "V" + (y + h) + "A" + rx + " " + ry + " 0 0 0 " + (cx + rx) + " " + (y + h) + "V" + y + "Z", class: "cyl" }, g);
    [h / 3, 2 * h / 3].forEach(function (d) {
      el("path", { d: "M" + (cx - rx) + " " + (y + d) + "A" + rx + " " + ry + " 0 0 0 " + (cx + rx) + " " + (y + d), class: "cyl-band" }, g);
    });
    el("ellipse", { cx: cx, cy: y, rx: rx, ry: ry, class: "cyl-top" }, g);
    if (label) txt(g, cx, y + h + ry + 46, label, "lab-fg", { mid: true });
    return g;
  }
  // a browser window with an address line
  function browser(parent, cx, cy, w, h, s) {
    var g = el("g", {}, parent);
    el("rect", { x: cx - w / 2, y: cy - h / 2, width: w, height: h, rx: 12, class: "card-fg" }, g);
    el("path", { d: "M" + (cx - w / 2) + " " + (cy - h / 2 + 40) + "H" + (cx + w / 2), class: "ln" }, g);
    [0, 1, 2].forEach(function (k) { el("circle", { cx: cx - w / 2 + 24 + k * 20, cy: cy - h / 2 + 20, r: 5, class: "dotf" }, g); });
    g.t = txt(g, cx, cy + 26, s, "mono-fg", { size: 24, mid: true });
    return g;
  }
  function packet(parent) {
    var g = el("g", { opacity: 0 }, parent);
    G.solid(g, G.box(G.iso({ ox: 0, oy: 10, k: 1 }), [-10, 0, -10], [20, 20, 20]));
    return g;
  }
  // move a packet along points: legs = [[point, seconds], ...]; returns the end time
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
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.38, ease: "power3.out" }, t);
  }
  function pulse(tl, node, t, s) {
    s = s || 1.1;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  return { txt: txt, card: card, seg: seg, arrow: arrow, box: box, service: service, cyl: cyl, browser: browser,
    packet: packet, travel: travel, pop: pop, pulse: pulse, CODE: CODE, COUNTER: COUNTER, LONG: LONG, LONG_S: LONG_S };
})();
'''.replace("__CODE__", CODE).replace("__COUNTER__", "#{:,}".format(COUNTER))

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): a long link becomes a 7-character short link.", body='''
          var top = el("g", {}, svg);
          US.txt(top, 130, 1032, "LONG LINK", "lab");
          US.card(top, 540, 1086, 820, 72, US.LONG, { start: true, size: 28, cls: "card", tcls: "mono" });
          US.arrow(top, [540, 1134], [540, 1200], "ln");
          var sh = US.card(top, 540, 1262, 540, 96, "sho.rt/" + US.CODE, { size: 44 });
          US.txt(top, 540, 1356, "SHORT LINK", "lab-fg", { mid: true });
          var tri = G.pill(svg, 540, 1446, "7 CHARS → 3.5 TRILLION LINKS", { align: "mid", size: 28 });
          US.pulse(tl, sh, C.seven - 0.05, 1.06);
          US.pulse(tl, tri, C.trillion - 0.05, 1.08);
''')
FR["02-shorten"] = dict(note="A long link comes in; the service hands back a short code.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var lg = US.card(top, 540, 1060, 820, 72, US.LONG, { start: true, size: 28, cls: "card", tcls: "mono" });
          US.seg(lines, [540, 1098], [540, 1180], "ln-dim");
          var sv = US.service(top, 540, 1276, "SHORTENER");
          var code = US.card(top, 540, 1428, 300, 76, US.CODE, { size: 40 });
          US.pop(tl, lg, C.long - 0.25);
          US.travel(tl, req, [540, 1100], [[[540, 1186], 0.4]], C.comes);
          US.pop(tl, sv, C.service - 0.3);
          tl.fromTo(code, { opacity: 0, y: -40 }, { opacity: 1, y: 0, duration: 0.42, ease: "power3.out" }, C.code - 0.2);
''')
FR["03-base62"] = dict(note="The code is a counter written in base 62: digits, lowercase, uppercase.", body='''
          var top = el("g", {}, svg);
          var ctr = US.card(top, 540, 1066, 600, 76, "COUNTER  " + US.COUNTER, { size: 28, cls: "card" });
          var strip = el("g", {}, top);
          var lab = US.txt(strip, 540, 1184, "BASE 62 = 10 + 26 + 26", "lab-fg", { mid: true });
          var cells = [["0-9", C.digits], ["a-z", C.lowercase], ["A-Z", C.uppercase]].map(function (c, k) {
            var g = US.card(strip, 300 + k * 240, 1262, 200, 84, c[0], { size: 38, cls: "card" });
            US.pop(tl, g, c[1] - 0.15);
            return g;
          });
          var res = US.card(top, 540, 1430, 380, 88, "= " + US.CODE, { size: 44 });
          US.pop(tl, ctr, C.counter - 0.3);
          US.pop(tl, lab, C.b62 - 0.2);
          US.pop(tl, res, C.letters - 0.05);
''')
FR["04-store"] = dict(note="Store code -> long link as one row in a key-value store.", css='''        .kv-h { fill: #161616; }
        .kv-g { stroke: #3c3c3a; stroke-width: 2; fill: none; }
        .row-hi { fill: none; stroke: #f2f2f0; stroke-width: 2.6; }
''', body='''
          var top = el("g", {}, svg);
          var X = 150, W1 = 270, W2 = 510, Y = 1120, H = 76;
          var tbl = el("g", {}, top);
          el("rect", { x: X, y: Y, width: W1 + W2, height: H * 2, rx: 10, class: "card" }, tbl);
          el("rect", { x: X + 1.2, y: Y + 1.2, width: W1 + W2 - 2.4, height: H - 1.2, rx: 9, class: "kv-h" }, tbl);
          el("path", { d: "M" + X + " " + (Y + H) + "H" + (X + W1 + W2) + "M" + (X + W1) + " " + Y + "V" + (Y + 2 * H), class: "kv-g" }, tbl);
          US.txt(tbl, X + 22, Y + 48, "KEY", "lab");
          US.txt(tbl, X + W1 + 22, Y + 48, "VALUE", "lab");
          var k = US.txt(top, X + 22, Y + H + 50, US.CODE, "mono-fg", { size: 34 });
          var v = US.txt(top, X + W1 + 22, Y + H + 48, US.LONG_S, "mono", { size: 28 });
          var hi = el("rect", { x: X + 4, y: Y + H + 4, width: W1 + W2 - 8, height: H - 8, rx: 7, class: "row-hi" }, top);
          var pill = G.pill(svg, 540, 1420, "KEY-VALUE STORE", { align: "mid", size: 28 });
          US.pop(tl, tbl, C.save - 0.25);
          US.pop(tl, k, C.code - 0.1);
          US.pop(tl, v, C.long - 0.1);
          tl.fromTo(hi, { opacity: 0 }, { opacity: 1, duration: 0.25 }, C.row - 0.05);
          US.pop(tl, pill, C.store - 0.1);
''')
FR["05-redirect"] = dict(note="Open the short link: look up the code, redirect to the long one.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          US.arrow(lines, [404, 1262], [712, 1262], "ln-dim");
          US.arrow(lines, [716, 1330], [408, 1330], "ln-dim");
          var bw = US.browser(top, 250, 1290, 300, 190, "sho.rt/" + US.CODE);
          US.txt(top, 250, 1432, "BROWSER", "lab-fg", { mid: true });
          var to = US.txt(bw, 250, 1316, "example.com/…", "mono-fg", { size: 24, mid: true });
          to.setAttribute("opacity", 0);
          var sv = US.service(top, 790, 1346, "SHORTENER");
          var rd = G.pill(svg, 540, 1100, "REDIRECT → LONG URL", { align: "mid", size: 28 });
          US.pop(tl, bw, C.opens - 0.3);
          US.travel(tl, req, [404, 1262], [[[716, 1262], 0.4]], C.short - 0.1);
          US.pulse(tl, sv, C.look, 1.08);
          US.pop(tl, rd, C.redirect - 0.1);
          var back = US.travel(tl, req, [716, 1330], [[[404, 1330], 0.4]], C.redirect);
          tl.fromTo(bw.t, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, Math.max(back, C.long - 0.1));
          tl.fromTo(to, { opacity: 0 }, { opacity: 1, duration: 0.25, immediateRender: false }, Math.max(back, C.long - 0.1) + 0.1);
''')
FR["06-cache"] = dict(note="Links are opened far more than made, so a cache sits in front of the store.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          US.seg(lines, [170, 1300], [770, 1300], "ln-dim");
          US.txt(top, 150, 1262, "READS", "lab");
          var st = US.cyl(top, 850, 1228, 72, 22, 132, "STORE");
          var ca = el("g", {}, top);
          US.box(ca, 560, 1336, 84);
          US.txt(ca, 560, 1408, "CACHE", "lab-fg", { mid: true });
          var often = G.pill(svg, 540, 1100, "OPENED MORE THAN MADE", { align: "mid", size: 28 });
          // before the cache: every read goes all the way to the store
          [0, 1].forEach(function (k) {
            US.travel(tl, req, [180, 1300], [[[770, 1300], 0.5], [[180, 1300], 0.5]], C.opened - 0.2 + k * 0.45);
          });
          US.pop(tl, often, C.often - 0.1);
          US.pop(tl, ca, C.cache - 0.3);
          // with the cache: reads stop at the cache and come straight back
          [0, 1, 2].forEach(function (k) {
            US.travel(tl, req, [180, 1300], [[[510, 1300], 0.32], [[180, 1300], 0.32]], C.front + 0.05 + k * 0.34);
          });
''')

CSS = '''
.kv-h { fill: #161616; }
.kv-g { stroke: #3c3c3a; stroke-width: 2; fill: none; }
.row-hi { fill: none; stroke: #f2f2f0; stroke-width: 2.6; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"overthink": "overthink", "seven": "seven", "trillion": "trillion",
                                  "links": "links"}, {}),
    ("f02-shorten", "02-shorten.html", {"long": "long", "comes": "comes", "service": "service", "short": "short",
                                        "code": "code"}, {}),
    ("f03-base62", "03-base62.html", {"counter": "counter", "b62": "sixty-two", "digits": "digits",
                                      "lowercase": "lowercase", "uppercase": "uppercase", "letters": "letters"}, {}),
    ("f04-store", "04-store.html", {"save": "save", "code": "code", "long": "long", "row": "row",
                                    "store": "store"}, {}),
    ("f05-redirect", "05-redirect.html", {"opens": "opens", "short": "short", "look": "look", "code": "code",
                                          "redirect": "redirect", "long": "long"}, {}),
    ("f06-cache", "06-cache.html", {"opened": "opened", "often": "often", "made": "made", "cache": "cache",
                                    "front": "front"}, {}),
    ("f07-recap", "07-recap.html", {"counter": "counter", "b62": "sixty-two", "store": "store",
                                    "redirect": "redirect", "trillions": "trillions"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "twelve": "twelve"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"overthink", "seven", "characters", "trillion"},
    {"long", "short", "code"},
    {"counter", "base", "sixty-two", "digits", "lowercase", "uppercase"},
    {"code", "row", "key-value", "store"},
    {"look", "redirect"},
    {"opened", "often", "cache"},
    {"counter", "sixty-two", "store", "redirect", "trillions"},
    {"save", "follow", "part", "twelve"},
]

EPISODE = "11"
STAGES = ["SHORTEN", "BASE 62", "STORE", "REDIRECT", "CACHE"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
# Step tag per frame (the recap and close share one).
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(STAGES)] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("counter", 0), ("sixty-two", 1), ("store", 2), ("redirect", 3)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["COUNTER", "BASE 62", "STORE", "REDIRECT"], ["counter", "b62", "store", "redirect"],
            "7 CHARACTERS, TRILLIONS OF LINKS", "trillions")
write_close(EP, 12, "twelve")
configure_build(EP, CONFIG)
add_css(EP, CSS)
print("ep11 templates written, code", CODE, "for counter", COUNTER)
