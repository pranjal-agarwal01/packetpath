import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd50-nat"

# NAT as home routers do it (NAPT): private RFC 1918 addresses inside, one public address outside, a translation
# table keyed by public port. The addresses and ports on screen are examples (203.0.113.7 is a documentation
# address, RFC 5737), and the table is labelled SIMPLIFIED.
SCENE = KIT + r'''// Episode 50's picture: a house outline with three devices inside, the router on its wall, the internet outside as a
// cloud, and the router's translation table as a small card of rows.
var NT = (function () {
  var el = G.el;
  // a house: roof and walls, from x0 to x1, floor at y
  function house(parent, x0, x1, y, h) {
    var g = el("g", {}, parent), mid = (x0 + x1) / 2;
    el("path", { d: "M" + x0 + " " + y + "V" + (y - h) + "L" + mid + " " + (y - h - 110) + "L" + x1 + " " + (y - h) + "V" + y + "Z", class: "nt-house" }, g);
    return g;
  }
  // a router: a flat box with two antennas and three lights
  function router(parent, cx, cy, label) {
    var g = el("g", {}, parent);
    el("rect", { x: cx - 70, y: cy - 24, width: 140, height: 48, rx: 10, class: "card-fg" }, g);
    el("path", { d: "M" + (cx - 46) + " " + (cy - 24) + "V" + (cy - 66) + "M" + (cx + 46) + " " + (cy - 24) + "V" + (cy - 66), class: "ln-fg" }, g);
    [-24, 0, 24].forEach(function (d) { el("circle", { cx: cx + d, cy: cy, r: 5, class: "fg" }, g); });
    if (label) g.lab = K.txt(g, cx, cy + 66, label, "lab-fg mid sm");
    return g;
  }
  return { house: house, router: router };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): one public IP for the whole home, shared through one table.", body='''
          NT.house(svg, 140, 640, 1420, 230);
          var devs = el("g", {}, svg);
          K.phone(devs, 230, 1330, null, 0.6);
          K.laptop(devs, 380, 1340, null, 0.7);
          var tv = el("g", {}, devs);
          el("rect", { x: 490, y: 1290, width: 110, height: 70, rx: 6, class: "card-fg" }, tv);
          el("path", { d: "M530 1380H560", class: "ln-fg" }, tv);
          var r = NT.router(svg, 390, 1180, null);
          var c = K.cloud(svg, 860, 1150, "INTERNET", 0.8);
          var one = G.pill(svg, 860, 1300, "1 PUBLIC IP", { align: "mid", size: 28, h: 50 });
          var tab = el("g", {}, svg);
          K.card(tab, 860, 1410, 300, 80, null, { lit: true });
          K.txt(tab, 860, 1420, "+ ONE TABLE", "lab-fg mid");
          K.punch(tl, one, C.one - 0.05, 1.08);
          K.punch(tl, tab, C.table - 0.05, 1.06);
''')
FR["02-scarce"] = dict(note="IPv4 has only about four billion addresses, so your provider usually gives your router just one.", body='''
          var big = K.txt(svg, 540, 1110, "≈ 4.3 BILLION", "k-num");
          K.txt(svg, 540, 1170, "IPv4 ADDRESSES, IN TOTAL", "lab mid");
          K.popIn(tl, big, C.four - 0.12);
          var p = el("g", {}, svg);
          K.card(p, 270, 1350, 260, 110, null, { lit: true });
          K.txt(p, 270, 1360, "PROVIDER", "lab-fg mid");
          var ar = K.arrow(svg, [410, 1350], [610, 1350]);
          var r = NT.router(svg, 770, 1350, "YOUR ROUTER");
          K.pop(tl, p, C.provider - 0.2);
          K.drawArrow(tl, ar, C.gives - 0.1, 0.4);
          K.pop(tl, r, C.router - 0.15);
          K.popIn(tl, G.pill(svg, 520, 1290, "JUST ONE", { align: "mid", size: 24, h: 42 }), C.one - 0.12);
''')
FR["03-private"] = dict(note="Inside, each device gets a private address that only works at home.", body='''
          NT.house(svg, 130, 950, 1440, 270);
          var rows = [[260, "PHONE", "192.168.1.5"], [540, "LAPTOP", "192.168.1.8"], [820, "TV", "192.168.1.9"]];
          rows.forEach(function (r, i) {
            var g = el("g", {}, svg);
            if (i === 0) K.phone(g, r[0], 1270, null, 0.55);
            else if (i === 1) K.laptop(g, r[0], 1270, null, 0.6);
            else { el("rect", { x: r[0] - 55, y: 1240, width: 110, height: 66, rx: 6, class: "card-fg" }, g); }
            K.txt(g, r[0], 1360, r[1], "lab-fg mid sm");
            K.txt(g, r[0], 1400, r[2], "lab mid sm");
            K.pop(tl, g, C.device - 0.2 + i * 0.25);
          });
          K.popIn(tl, G.pill(svg, 540, 1110, "PRIVATE: ONLY WORKS AT HOME", { align: "mid", size: 24, h: 42, outline: true }), C.private - 0.12);
''')
FR["04-swap"] = dict(note="Your laptop sends a request. The router swaps in its public address and a port, and notes it in a table.", body='''
          var lp = K.laptop(svg, 180, 1080, "LAPTOP", 0.6);
          var r = NT.router(svg, 540, 1080, "ROUTER");
          var c = K.cloud(svg, 900, 1070, null, 0.6);
          var a1 = K.arrow(svg, [270, 1080], [450, 1080]);
          var a2 = K.arrow(svg, [630, 1080], [810, 1080]);
          K.drawArrow(tl, a1, C.sends - 0.1, 0.35);
          var from1 = K.txt(svg, 360, 1050, "192.168.1.8", "lab mid sm");
          K.reveal(tl, from1, C.request - 0.2);
          K.drawArrow(tl, a2, C.swaps - 0.1, 0.35);
          var from2 = K.txt(svg, 720, 1050, "203.0.113.7", "lab-fg mid sm");
          K.reveal(tl, from2, C.public - 0.15);
          var t = K.sheet(svg, 220, 1240, 640, [{ t: "PUBLIC PORT → DEVICE", c: "lab-fg" }, { t: "40001 → 192.168.1.8", c: "k-code" }], { lh: 54 });
          K.pop(tl, t, C.table - 0.25);
          K.txt(svg, 930, 1478, "SIMPLIFIED", "lab end sm");
''')
FR["05-reply"] = dict(note="The reply comes back to that port, and the router passes it to your laptop.", body='''
          var c = K.cloud(svg, 900, 1070, null, 0.6);
          var r = NT.router(svg, 540, 1080, "ROUTER");
          var lp = K.laptop(svg, 180, 1080, "LAPTOP", 0.6);
          var a1 = K.arrow(svg, [810, 1080], [630, 1080]);
          var a2 = K.arrow(svg, [450, 1080], [270, 1080]);
          K.drawArrow(tl, a1, C.reply - 0.1, 0.4);
          K.reveal(tl, K.txt(svg, 720, 1050, "TO PORT 40001", "lab-fg mid sm"), C.port - 0.2);
          var t = K.sheet(svg, 220, 1240, 640, [{ t: "PUBLIC PORT → DEVICE", c: "lab-fg" }, { t: "40001 → 192.168.1.8", c: "k-code" }], { lh: 54 });
          var hit = el("rect", { x: 236, y: 1316, width: 608, height: 52, rx: 8, class: "nt-hit" }, svg);
          K.reveal(tl, hit, C.router - 0.1);
          K.drawArrow(tl, a2, C.passes - 0.1, 0.4);
          K.punch(tl, lp, C.laptop - 0.05, 1.08);
''')
FR["06-drop"] = dict(note="A packet with no entry gets dropped, so by default, strangers can't start a connection to you.", body='''
          var c = K.cloud(svg, 880, 1080, "STRANGER", 0.6);
          var r = NT.router(svg, 450, 1090, "ROUTER");
          var pk = K.packet(svg, 24);
          K.travel(tl, pk, [780, 1100], [560, 1100], C.packet - 0.2, 0.6);
          var x = K.cross(svg, 590, 1020, 24);
          K.popIn(tl, x, C.dropped - 0.12);
          var t = K.sheet(svg, 220, 1240, 640, [{ t: "PORT 51500 → ?", c: "k-code" }, { t: "NO ENTRY: DROPPED", c: "lab-fg" }], { lh: 54 });
          K.pop(tl, t, C.entry - 0.2);
          K.pop(tl, G.pill(svg, 540, 1450, "BY DEFAULT, NO WAY IN", { align: "mid", size: 26, h: 46, outline: true }), C.default - 0.15);
''')

CSS = '''
.nt-house { fill: none; stroke: #8c8c8a; stroke-width: 3; stroke-linejoin: round; }
.nt-hit { fill: none; stroke: #f2f2f0; stroke-width: 3; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"home": "home", "one": "one", "public": "public", "devices": "devices",
                                  "share": "share", "table": "table"}, {}),
    ("f02-scarce", "02-scarce.html", {"ipv4": "ipv4", "four": "four", "billion": "billion",
                                      "provider": "provider", "gives": "gives", "router": "router",
                                      "one": "one"}, {}),
    ("f03-private", "03-private.html", {"device": "device", "private": "private", "home": "home"}, {}),
    ("f04-swap", "04-swap.html", {"laptop": "laptop", "sends": "sends", "request": "request", "swaps": "swaps",
                                  "public": "public", "port": "port", "table": "table"}, {}),
    ("f05-reply", "05-reply.html", {"reply": "reply", "port": "port", "router": "router", "passes": "passes",
                                    "laptop": "laptop"}, {}),
    ("f06-drop", "06-drop.html", {"packet": "packet", "entry": "entry", "dropped": "dropped",
                                  "default": "default", "strangers": "strangers"}, {}),
    ("f07-recap", "07-recap.html", {"private": "private", "outside": "outside", "table": "table",
                                    "nat": "nat"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n51": "fifty-one"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"one", "public", "ip", "share", "table"},
    {"ipv4", "four", "billion", "router", "one"},
    {"device", "private", "home"},
    {"swaps", "public", "address", "port", "table"},
    {"reply", "port", "passes", "laptop"},
    {"entry", "dropped", "default", "strangers"},
    {"private", "inside", "outside", "table", "nat"},
    {"save", "follow", "part", "fifty-one"},
]

EPISODE = "50"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["ONE IP", "LAN", "SWAP", "REPLY", "DROP"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["ONE PUBLIC ADDRESS", "PRIVATE ADDRESSES", "THE SWAP", "THE REPLY", "NO ENTRY, NO WAY IN"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("private", 1), ("outside", 0), ("table", 2)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["PRIVATE INSIDE", "ONE ADDRESS OUTSIDE", "A TABLE IN BETWEEN"], ["private", "outside", "table"],
            "THAT IS NAT", "nat")
write_close(EP, 51, "fifty-one")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS + CSS)
print("ep50 templates written")
