import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css

EP = "sd15-dns"

SCENE = r'''// Episode 15's picture: your LAPTOP asks a RESOLVER, and the resolver asks a column of three name
// servers in turn: ROOT, then .COM (the top-level domain), then Google's own (authoritative) servers.
// Lines are drawn first and the boxes on top with filled faces, so lines plug into them.
var DN = (function () {
  var el = G.el;
  var LAP = [190, 1280], RES = [440, 1310], COLX = 700, COLY = [1130, 1280, 1430];
  var NAMES = ["ROOT", ".COM", "GOOGLE NS"], SUBS = ["( . )", "TOP-LEVEL", "AUTHORITATIVE"], OUT = [485, 1268];

  function seg(parent, a, b, cls) {
    return el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: cls || "ln-dim" }, parent);
  }
  function box(parent, ox, oy, s, cls) {
    var g = el("g", cls ? { class: cls } : {}, parent);
    G.wire(g, G.box(G.iso({ ox: ox, oy: oy, k: 1 }), [-s / 2, 0, -s / 2], [s, s, s]), { fill: true });
    return g;
  }
  function laptop(parent, label) {
    var g = el("g", {}, parent), x = LAP[0], y = LAP[1];
    el("rect", { x: x - 65, y: y - 48, width: 130, height: 84, rx: 8, class: "card-fg" }, g);
    el("path", { d: "M" + (x - 86) + " " + (y + 48) + "H" + (x + 86) + "L" + (x + 74) + " " + (y + 36) + "H" + (x - 74) + "Z", class: "card-fg" }, g);
    if (label !== false) el("text", { x: x, y: y + 96, class: "lab-fg mid" }, g).textContent = "LAPTOP";
    return g;
  }
  function resolver(parent, sub) {
    var g = el("g", {}, parent);
    box(g, RES[0], RES[1], 80);
    el("text", { x: RES[0], y: RES[1] + 76, class: "lab-fg mid" }, g).textContent = "RESOLVER";
    if (sub) g.sub = el("text", { x: RES[0], y: RES[1] + 108, class: "lab mid" }, g);
    if (sub) g.sub.textContent = sub;
    return g;
  }
  // name server k of the column (0 root, 1 .com, 2 google), labelled to its right; g.sub is the second line
  function ns(parent, k, label) {
    var g = el("g", {}, parent);
    box(g, COLX, COLY[k], 62);
    if (label !== false) {
      el("text", { x: COLX + 56, y: COLY[k] - 30, class: "lab-fg" }, g).textContent = NAMES[k];
      g.sub = el("text", { x: COLX + 56, y: COLY[k] + 2, class: "sub-l" }, g);
      g.sub.textContent = SUBS[k];
    }
    return g;
  }
  // a speech bubble sized for Geist Mono with its letter-spacing (G.bubble runs a little tight)
  function bubble(parent, x, y, text, o) {
    o = o || {};
    var size = o.size || 30, w = text.length * size * 0.64 + 44, h = size + 30;
    var g = el("g", {}, parent);
    var tx = o.tail === "right" ? x + w - 34 : x + 26;
    el("path", { d: "M" + tx + " " + (y + h / 2 - 2) + "l8 18l10 -18z", class: "pill" }, g);
    el("rect", { x: x, y: y - h / 2, width: w, height: h, rx: h / 2, class: "pill" }, g);
    var t = el("text", { x: x + 22, y: y + size * 0.36, class: "pill-t" }, g);
    t.setAttribute("style", "font-size:" + size + "px");
    t.textContent = text;
    return g;
  }
  function inPt(k) { return [COLX - 40, COLY[k] - 22]; }
  function fan(parent, k, cls) { return seg(parent, OUT, inPt(k), cls || "ln"); }
  function lapLine(parent, cls) { return seg(parent, [LAP[0] + 70, LAP[1]], [RES[0] - 50, LAP[1]], cls || "ln"); }
  function packet(parent) {
    var g = el("g", { opacity: 0 }, parent);
    G.solid(g, G.box(G.iso({ ox: 0, oy: 10, k: 1 }), [-10, 0, -10], [20, 20, 20]));
    return g;
  }
  // move a packet along points: legs = [[point, seconds], ...]; returns the end time
  function travel(tl, parent, start, legs, t, node) {
    var p = node || packet(parent), at = t, from = start;
    tl.fromTo(p, { x: from[0], y: from[1], opacity: 0 }, { opacity: 1, duration: 0.08, immediateRender: false }, at);
    legs.forEach(function (leg) {
      tl.fromTo(p, { x: from[0], y: from[1] }, { x: leg[0][0], y: leg[0][1], duration: leg[1], ease: "power1.inOut", immediateRender: false }, at);
      at += leg[1]; from = leg[0];
    });
    tl.fromTo(p, { opacity: 1 }, { opacity: 0, duration: 0.1, immediateRender: false }, at - 0.05);
    return at;
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, t);
  }
  function show(tl, node, t) {
    tl.fromTo(node, { opacity: 0 }, { opacity: 1, duration: 0.35, ease: "power2.out" }, t);
  }
  function pulse(tl, node, t, s) {
    s = s || 1.1;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  return { seg: seg, box: box, bubble: bubble, laptop: laptop, resolver: resolver, ns: ns, fan: fan, lapLine: lapLine, inPt: inPt,
    packet: packet, travel: travel, pop: pop, show: show, pulse: pulse, LAP: LAP, RES: RES, OUT: OUT, COLX: COLX, COLY: COLY };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): the laptop asks for google.com; four servers, still dim, will find it.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg);
          DN.lapLine(lines, "ln-dim");
          [0, 1, 2].forEach(function (k) { DN.fan(lines, k, "ln-dim"); });
          var ghosts = [DN.resolver(top), DN.ns(top, 0, false), DN.ns(top, 1, false), DN.ns(top, 2, false)];
          ghosts.forEach(function (g) { g.setAttribute("opacity", 0.3); });
          DN.laptop(top);
          var ask = DN.bubble(svg, 120, 1110, "google.com → ?", { size: 32 });
          var four = G.pill(svg, 120, 1468, "4 SERVERS FIND IT", { size: 30, h: 54 });
          DN.pulse(tl, ask, C.googlecom - 0.05, 1.06);
          DN.pulse(tl, four, C.four - 0.05);
          ghosts.forEach(function (g, i) {
            tl.fromTo(g, { opacity: 0.3 }, { opacity: 0.85, duration: 0.3, immediateRender: false }, C.four + 0.1 + i * 0.12);
          });
''')
FR["02-resolver"] = dict(note="Your laptop asks a resolver, usually run by your internet provider.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var ln = DN.lapLine(lines);
          DN.laptop(top);
          var r = DN.resolver(top, "USUALLY YOUR ISP");
          r.sub.setAttribute("opacity", 0);
          tl.fromTo(r, { opacity: 0, y: -14 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, C.asks - 0.25);
          G.draw(tl, ln, C.asks - 0.25, 0.35);
          DN.travel(tl, req, [DN.LAP[0] + 70, DN.LAP[1] - 10], [[[DN.RES[0] - 50, DN.LAP[1] - 10], 0.45]], C.asks);
          DN.show(tl, r.sub, C.usually - 0.1);
''')
FR["03-root"] = dict(note="Not cached, so the resolver starts at a root server: who handles .com?", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          DN.lapLine(lines, "ln-dim");
          var f = DN.fan(lines, 0);
          var lap = DN.laptop(top); lap.setAttribute("opacity", 0.35);
          DN.resolver(top);
          var root = DN.ns(top, 0);
          DN.pop(tl, root, C.root - 0.3);
          G.draw(tl, f, C.root - 0.3, 0.4);
          DN.travel(tl, req, DN.OUT, [[DN.inPt(0), 0.5]], C.root);
          var q = DN.bubble(svg, 120, 1110, "WHO HANDLES .COM?", { size: 30, tail: "right" });
          DN.pop(tl, q, C.who - 0.1);
''')
FR["04-tld"] = dict(note="The root points it to the .com servers, the top-level domain.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          DN.fan(lines, 0, "ln-dim");
          var f = DN.fan(lines, 1);
          DN.resolver(top);
          var root = DN.ns(top, 0); root.setAttribute("opacity", 0.4);
          var com = DN.ns(top, 1);
          // the root answers with a referral: it lights up, then the .com servers appear below it
          tl.fromTo(root, { opacity: 0.4 }, { opacity: 1, duration: 0.2, immediateRender: false }, C.root - 0.1);
          tl.fromTo(root, { opacity: 1 }, { opacity: 0.4, duration: 0.4, immediateRender: false }, C.points + 0.3);
          DN.pop(tl, com, C.points + 0.15);
          G.draw(tl, f, C.com - 0.35, 0.35);
          DN.travel(tl, req, DN.OUT, [[DN.inPt(1), 0.45]], C.com);
          var tld = G.pill(svg, 120, 1110, "TOP-LEVEL DOMAIN", { size: 30, h: 54 });
          DN.pop(tl, tld, C.toplevel - 0.1);
''')
FR["05-auth"] = dict(note="Those point to Google's own name servers, the authoritative ones, which hold the real address.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          DN.fan(lines, 0, "ln-dim"); DN.fan(lines, 1, "ln-dim");
          var f = DN.fan(lines, 2);
          DN.resolver(top);
          [0, 1].forEach(function (k) { DN.ns(top, k).setAttribute("opacity", 0.4); });
          var g = DN.ns(top, 2);
          DN.pop(tl, g, C.googles - 0.2);
          G.draw(tl, f, C.name - 0.1, 0.35);
          DN.travel(tl, req, DN.OUT, [[DN.inPt(2), 0.45]], C.name + 0.2);
          g.sub.setAttribute("opacity", 0);
          tl.fromTo(g.sub, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.authoritative - 0.1);
          var real = G.pill(svg, 120, 1110, "HOLDS THE REAL ADDRESS", { size: 30, h: 54 });
          DN.pop(tl, real, C.real - 0.1);
''')
FR["06-cache"] = dict(note="The resolver hands the IP address back to your laptop and caches it, so next time it skips the trip.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          DN.lapLine(lines); DN.fan(lines, 2, "ln-dim");
          var col = el("g", {}, top);
          [0, 1, 2].forEach(function (k) { DN.ns(col, k, k === 2); });
          col.setAttribute("opacity", 0.4);
          DN.laptop(top);
          DN.resolver(top);
          var ip = G.pill(req, 0, 0, "IP ADDRESS", { align: "mid", size: 26, h: 44 });
          ip.setAttribute("opacity", 0);
          DN.travel(tl, req, DN.inPt(2), [[[DN.RES[0] + 20, DN.RES[1] - 120], 0.5], [[DN.LAP[0] + 10, DN.LAP[1] - 90], 0.6]], C.hands - 0.3, ip);
          var cached = G.pill(svg, DN.RES[0], 1420, "CACHED", { align: "mid", size: 28, outline: true });
          DN.pop(tl, cached, C.caches - 0.1);
          var skip = G.pill(svg, 120, 1110, "NEXT TIME: NO TRIP", { size: 30, h: 54 });
          DN.pop(tl, skip, C.skips - 0.1);
          tl.fromTo(col, { opacity: 0.4 }, { opacity: 0.15, duration: 0.4, immediateRender: false }, C.skips);
''')

CSS = '''
.sub-l { font: 500 24px "Geist Mono", monospace; fill: #8c8c8a; letter-spacing: 0.08em; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"laptop": "laptop", "googlecom": "google.com", "four": "four", "servers": "servers"}, {}),
    ("f02-resolver", "02-resolver.html", {"asks": "asks", "resolver": "resolver", "usually": "usually",
                                          "provider": "provider"}, {}),
    ("f03-root", "03-root.html", {"resolver": "resolver", "cached": "cached", "root": "root", "who": "who",
                                  "handles": "handles"}, {}),
    ("f04-tld", "04-tld.html", {"root": "root", "points": "points", "com": "com", "toplevel": "top-level"}, {}),
    ("f05-auth", "05-auth.html", {"googles": "google's", "name": "name", "authoritative": "authoritative",
                                  "real": "real"}, {}),
    ("f06-cache", "06-cache.html", {"hands": "hands", "ip": "ip", "laptop": "laptop", "caches": "caches",
                                    "skips": "skips"}, {}),
    ("f07-recap", "07-recap.html", {"resolver": "resolver", "root": "root", "toplevel": "top-level",
                                    "authoritative": "authoritative", "next": "next"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow", "sixteen": "sixteen"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"laptop", "google.com", "four", "servers"},
    {"resolver", "internet", "provider"},
    {"resolver", "cached", "root", "handles"},
    {"root", "points", "com", "top-level", "domain"},
    {"google's", "name", "authoritative", "real", "address"},
    {"ip", "address", "caches", "skips"},
    {"resolver", "root", "top-level", "authoritative", "next"},
    {"save", "follow", "part", "sixteen"},
]

EPISODE = "15"
STAGES = ["RESOLVER", "ROOT", "TLD", "AUTH", "CACHE"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
# Step tag per frame (the recap and close share one).
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in
                           enumerate(["RESOLVER", "ROOT", "TOP-LEVEL DOMAIN", "AUTHORITATIVE", "CACHE"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("resolver", 0), ("root", 1), ("top-level", 2), ("authoritative", 3)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["RESOLVER", "ROOT", "TOP-LEVEL", "AUTHORITATIVE"], ["resolver", "root", "toplevel", "authoritative"],
            "EACH ONE KNOWS WHO'S NEXT", "next")
write_close(EP, 16, "sixteen")
configure_build(EP, CONFIG)
add_css(EP, CSS)
print("ep15 templates written")
