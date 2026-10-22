import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css

EP = "sd17-rate-limiter-design"

SCENE = r'''// Episode 17's picture: a CLIENT on the left, three SERVERS on the right, and between them the one
// place a rate limiter belongs: the API GATEWAY every request passes through.
var RL = (function () {
  var el = G.el;
  var CLI = [190, 1290], MID = [500, 1290], SX = 850, SY = [1175, 1305, 1435];

  function seg(parent, a, b, cls) {
    return el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: cls || "ln-dim" }, parent);
  }
  function box(parent, ox, oy, s, cls) {
    var g = el("g", cls ? { class: cls } : {}, parent);
    G.wire(g, G.box(G.iso({ ox: ox, oy: oy, k: 1 }), [-s / 2, 0, -s / 2], [s, s, s]), { fill: true });
    return g;
  }
  function phone(parent) {
    var g = el("g", {}, parent), x = CLI[0], y = CLI[1];
    el("rect", { x: x - 48, y: y - 78, width: 96, height: 156, rx: 16, class: "card-fg" }, g);
    el("path", { d: "M" + (x - 16) + " " + (y + 60) + "H" + (x + 16), class: "ln" }, g);
    el("text", { x: x, y: y + 120, class: "lab-fg mid" }, g).textContent = "CLIENT";
    return g;
  }
  function servers(parent) {
    var g = el("g", {}, parent);
    SY.forEach(function (y) { box(g, SX, y, 56); });
    el("text", { x: SX, y: 1098, class: "lab-fg mid" }, g).textContent = "SERVERS";
    return g;
  }
  function srvIn(k) { return [SX - 38, SY[k] - 18]; }
  // the wires: client -> middle, middle -> each server
  function wires(parent, cls) {
    var g = el("g", {}, parent);
    seg(g, [CLI[0] + 54, CLI[1]], [MID[0] - 60, MID[1]], cls || "ln");
    [0, 1, 2].forEach(function (k) { seg(g, [MID[0] + 50, MID[1] - 10], srvIn(k), cls || "ln"); });
    return g;
  }
  // the empty place in the middle: a dashed square with a question mark
  function slot(parent) {
    var g = el("g", {}, parent);
    el("rect", { x: MID[0] - 60, y: MID[1] - 60, width: 120, height: 120, rx: 14, class: "slot" }, g);
    el("text", { x: MID[0], y: MID[1] + 24, class: "qm" }, g).textContent = "?";
    return g;
  }
  function gateway(parent) {
    var g = el("g", {}, parent);
    box(g, MID[0], MID[1] + 44, 84);
    el("text", { x: MID[0], y: MID[1] + 120, class: "lab-fg mid" }, g).textContent = "API GATEWAY";
    return g;
  }
  function net(parent, middle) {
    var g = el("g", {}, parent);
    wires(g, middle === "slot" ? "ln-dim" : "ln");
    phone(g);
    servers(g);
    if (middle === "slot") g.mid = slot(g);
    if (middle === "gateway") g.mid = gateway(g);
    return g;
  }
  function chip(parent, x, y, text, o) {
    return G.pill(parent, x, y, text, Object.assign({ align: "mid", size: 24, h: 40 }, o || {}));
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
  function cross(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", { opacity: 0 }, g);
    el("circle", { r: 18, class: "x-c" }, i);
    el("path", { d: "M-7 -7L7 7M7 -7L-7 7", class: "x-m" }, i);
    return i;
  }
  // a small token bucket (Episode 06's), with n tokens, centred on (x, y)
  function bucket(parent, x, y, n) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent);
    el("path", { d: "M-58 -46L-46 46Q-45 52 -38 52H38Q45 52 46 46L58 -46", class: "bkt" }, g);
    el("path", { d: "M-64 -46H64", class: "bkt-rim" }, g);
    [[-24, 30], [0, 30], [24, 30], [-12, 8], [12, 8]].slice(0, n).forEach(function (p) {
      el("circle", { cx: p[0], cy: p[1], r: 11, class: "tok" }, g);
      el("circle", { cx: p[0], cy: p[1], r: 6, class: "tok-in" }, g);
    });
    return g;
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, t);
  }
  function pulse(tl, node, t, s) {
    s = s || 1.1;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  return { seg: seg, box: box, phone: phone, servers: servers, srvIn: srvIn, wires: wires, slot: slot, gateway: gateway,
    net: net, chip: chip, packet: packet, travel: travel, cross: cross, bucket: bucket, pop: pop, pulse: pulse,
    CLI: CLI, MID: MID, SX: SX, SY: SY };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): client and servers, and an empty place in between. Where does the limiter sit?", body='''
          var n = RL.net(svg, "slot");
          var ask = G.pill(svg, 540, 1110, "WHERE DOES IT SIT?", { align: "mid", size: 30, h: 54 });
          RL.pulse(tl, n.mid, C.algorithm - 0.05, 1.08);
          RL.pulse(tl, ask, C.sits - 0.05);
''')
FR["02-server"] = dict(note="Not on the client: anyone can edit client code. The limit lives on your side.", body='''
          var n = RL.net(svg, "slot");
          var lim = RL.chip(svg, RL.CLI[0], 1172, "LIMITER");
          var no = RL.cross(svg, RL.CLI[0] + 94, 1172);
          tl.fromTo(no, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.client - 0.05);
          tl.fromTo(lim, { opacity: 1 }, { opacity: 0.35, duration: 0.3, immediateRender: false }, C.edit);
          // your side: everything from the middle to the servers
          var side = el("g", {}, svg);
          el("rect", { x: 405, y: 1062, width: 560, height: 418, rx: 18, class: "side" }, side);
          RL.chip(side, 520, 1440, "YOUR SIDE", { size: 26, h: 44 });
          tl.fromTo(side, { opacity: 0 }, { opacity: 1, duration: 0.4, ease: "power2.out" }, C.side - 0.25);
''')
FR["03-gateway"] = dict(note="Put it in front of your servers, often in the API gateway, so every request passes it.", body='''
          var top = el("g", {}, svg), req = el("g", {}, svg);
          var n = RL.net(top, "slot");
          var gw = RL.gateway(svg);
          tl.fromTo(n.mid, { opacity: 1 }, { opacity: 0, duration: 0.25, immediateRender: false }, C.gateway - 0.35);
          tl.fromTo(gw, { opacity: 0, y: -16 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, C.gateway - 0.3);
          var lim = RL.chip(svg, RL.MID[0], 1172, "LIMITER");
          RL.pop(tl, lim, C.gateway + 0.15);
          [0, 1, 2].forEach(function (k) {
            RL.travel(tl, req, [RL.CLI[0] + 54, RL.CLI[1] - 10],
              [[[RL.MID[0] - 30, RL.MID[1] - 10], 0.32], [RL.srvIn(k), 0.32]], C.passes - 0.45 + k * 0.28);
          });
''')
FR["04-key"] = dict(note="What does it count? Requests per user, per API key, or per IP.", body='''
          var n = RL.net(svg, "gateway");
          var lim = RL.chip(svg, RL.MID[0], 1172, "LIMITER");
          n.setAttribute("opacity", 0.4);
          var per = G.pill(svg, 540, 1060, "COUNT REQUESTS PER:", { align: "mid", size: 28, outline: true });
          RL.pop(tl, per, C.count - 0.1);
          var keys = [["USER ID", 235, C.user], ["API KEY", 455, C.key], ["IP", 655, C.ip]];
          keys.forEach(function (k) {
            var c = RL.chip(svg, k[1], 1460, k[0], { size: 30, h: 52 });
            RL.pop(tl, c, k[2] - 0.12);
          });
''')
FR["05-idip"] = dict(note="Logged-in users by ID, anonymous ones by IP; each gets its own token bucket (part 6).", css='''        .who { font: 500 24px "Geist Mono", monospace; fill: #8c8c8a; letter-spacing: 0.1em; }
''', body='''
          function row(y, label, key, dashed) {
            var g = el("g", {}, svg);
            el("circle", { cx: 170, cy: y - 16, r: 16, class: dashed ? "usr-d" : "usr-h" }, g);
            el("path", { d: "M138 " + (y + 30) + "Q170 " + (y - 2) + " 202 " + (y + 30), class: dashed ? "usr-d" : "usr-b" }, g);
            el("text", { x: 240, y: y - 22, class: "who" }, g).textContent = label;
            var c = RL.chip(g, 240 + (key.length * 26 * 0.64 + 32) / 2, y + 22, key, { size: 26, h: 44 });
            var a = el("g", {}, g);
            el("path", { d: "M620 " + y + "H700", class: "ln-fg" }, a);
            G.arrowHead(a, 702, y, 0);
            return { g: g, c: c, a: a };
          }
          var r1 = row(1150, "LOGGED IN", "ID 42");
          var r2 = row(1350, "ANONYMOUS", "IP 203.0.113.7", true);
          var b1 = RL.bucket(svg, 800, 1150, 4), b2 = RL.bucket(svg, 800, 1350, 4);
          RL.pop(tl, r1.g, C.loggedin - 0.1);
          tl.fromTo(r1.c, { opacity: 0.25 }, { opacity: 1, duration: 0.25, immediateRender: false }, C.id - 0.1);
          RL.pop(tl, r2.g, C.anonymous - 0.1);
          tl.fromTo(r2.c, { opacity: 0.25 }, { opacity: 1, duration: 0.25, immediateRender: false }, C.ip - 0.1);
          [r1.c, r2.c].forEach(function (c) { c.setAttribute("opacity", 0.25); });
          [r1.a, r2.a, b1, b2].forEach(function (n) { n.setAttribute("opacity", 0); });
          [[r1.a, b1], [r2.a, b2]].forEach(function (p, i) {
            tl.fromTo(p, { opacity: 0 }, { opacity: 1, duration: 0.35, ease: "power2.out", immediateRender: false }, C.counting - 0.1 + i * 0.2);
          });
          var tb = G.pill(svg, 540, 1470, "TOKEN BUCKET · PART 6", { align: "mid", size: 28 });
          RL.pop(tl, tb, C.bucket - 0.1);
''')
FR["06-reply"] = dict(note="Over the limit? Send a 429, with a Retry-After header saying when to come back.", css='''        .code { font: 600 92px "Geist Mono", monospace; fill: #f2f2f0; letter-spacing: 0.02em; }
        .msg { font: 500 32px "Geist Mono", monospace; fill: #c9c9c7; letter-spacing: 0.06em; }
        .hdr { font: 500 32px "Geist Mono", monospace; fill: #f2f2f0; }
        .note { font: 400 24px "Geist Mono", monospace; fill: #6e6e6c; letter-spacing: 0.06em; }
''', body='''
          var over = G.pill(svg, 540, 1060, "OVER THE LIMIT", { align: "mid", size: 28, outline: true });
          RL.pop(tl, over, C.limit - 0.15);
          var card = el("g", {}, svg);
          el("rect", { x: 170, y: 1120, width: 740, height: 330, rx: 16, class: "card-fg" }, card);
          el("text", { x: 220, y: 1238, class: "code" }, card).textContent = "429";
          el("text", { x: 220, y: 1296, class: "msg" }, card).textContent = "TOO MANY REQUESTS";
          el("path", { d: "M220 1330H860", class: "ln-dim" }, card);
          var h = el("g", {}, card);
          el("text", { x: 220, y: 1392, class: "hdr" }, h).textContent = "Retry-After: 30";
          el("text", { x: 860, y: 1392, class: "note", "text-anchor": "end" }, h).textContent = "(example)";
          RL.pop(tl, card, C.r429 - 0.12);
          tl.fromTo(h, { opacity: 0, x: -12 }, { opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }, C.retryafter - 0.1);
''')

CSS = '''
.slot { fill: none; stroke: #8c8c8a; stroke-width: 2.4; stroke-dasharray: 8 8; }
.qm { font: 600 64px "Geist Mono", monospace; fill: #8c8c8a; text-anchor: middle; }
.side { fill: none; stroke: #f2f2f0; stroke-width: 2.4; stroke-dasharray: 10 10; }
.bkt { fill: #0b0b0b; stroke: #c9c9c7; stroke-width: 3; stroke-linejoin: round; }
.bkt-rim { stroke: #f2f2f0; stroke-width: 4; stroke-linecap: round; fill: none; }
.tok { fill: #f2f2f0; }
.tok-in { fill: none; stroke: #050505; stroke-width: 2.4; }
.usr-h { fill: none; stroke: #f2f2f0; stroke-width: 3; }
.usr-b { fill: none; stroke: #f2f2f0; stroke-width: 3; stroke-linecap: round; }
.usr-d { fill: none; stroke: #8c8c8a; stroke-width: 3; stroke-dasharray: 5 6; stroke-linecap: round; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"limiter": "limiter", "algorithm": "algorithm", "sits": "sits"}, {}),
    ("f02-server", "02-server.html", {"client": "client", "edit": "edit", "side": "side"}, {}),
    ("f03-gateway", "03-gateway.html", {"servers": "servers", "gateway": "gateway", "passes": "passes"}, {}),
    ("f04-key", "04-key.html", {"count": "count", "user": "user", "key": "key", "ip": "ip"}, {}),
    ("f05-idip", "05-idip.html", {"loggedin": "logged-in", "id": "id", "anonymous": "anonymous", "ip": "ip",
                                  "counting": "counting", "bucket": "bucket"}, {}),
    ("f06-reply", "06-reply.html", {"limit": "limit", "r429": "429", "retryafter": "retry-after"}, {}),
    ("f07-recap", "07-recap.html", {"server": "server", "gateway": "gateway", "user": "user",
                                    "answered": "answered"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "eighteen": "eighteen"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"rate", "limiter", "algorithm", "sits"},
    {"client", "edit", "limit", "side"},
    {"front", "servers", "api", "gateway", "passes"},
    {"count", "user", "api", "key", "ip"},
    {"id", "anonymous", "ip", "token", "bucket", "six"},
    {"limit", "429", "retry-after", "header"},
    {"server", "side", "gateway", "user", "429"},
    {"save", "follow", "part", "eighteen"},
]

EPISODE = "17"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["SERVER", "GATEWAY", "KEY", "ID/IP", "REPLY"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
# Step tag per frame (the recap and close share one).
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in
                           enumerate(["SERVER SIDE", "API GATEWAY", "WHAT TO COUNT", "ID OR IP", "THE REPLY"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("server", 0), ("gateway", 1), ("user", 3)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["SERVER SIDE", "AT THE GATEWAY", "PER USER"], ["server", "gateway", "user"],
            "ANSWERED WITH A 429", "answered")
write_close(EP, 18, "eighteen")
configure_build(EP, CONFIG)
add_css(EP, CSS)
print("ep17 templates written")
