import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css

EP = "sd10-whatsapp"

SCENE = r'''// Episode 10's picture (simplified): your phone, your friend's phone, and WhatsApp's server between them.
// The message always goes phone -> server -> phone, sealed; the ticks under your phone show how far it got.
var WA = (function () {
  var el = G.el;
  var YOU = [210, 1290], FRIEND = [870, 1290], SRV = [540, 1140], TICKY = 1478;

  function phone(parent, p, label, cls) {
    var g = el("g", cls ? { class: cls } : {}, parent);
    el("rect", { x: p[0] - 65, y: p[1] - 100, width: 130, height: 200, rx: 18, class: "ph" }, g);
    el("path", { d: "M" + (p[0] - 14) + " " + (p[1] - 86) + "H" + (p[0] + 14), class: "ph-l" }, g);
    if (label) {
      var t = el("text", { x: p[0], y: p[1] + 142, class: "lab-fg mid" }, g);
      t.textContent = label;
      if (cls) t.setAttribute("data-layout-allow-overlap", "");
    }
    return g;
  }
  // a chat bubble (two text lines) inside a phone
  function bubble(parent, x, y) {
    var g = el("g", {}, parent);
    el("rect", { x: x - 46, y: y - 28, width: 92, height: 56, rx: 12, class: "bub" }, g);
    el("path", { d: "M" + (x - 30) + " " + (y - 8) + "H" + (x + 28) + "M" + (x - 30) + " " + (y + 10) + "H" + (x + 14), class: "bub-l" }, g);
    return g;
  }
  // a sealed envelope with a padlock; s scales it
  function envelope(parent, s) {
    s = s || 1;
    var g = el("g", {}, parent), w = 64 * s, h = 44 * s;
    el("rect", { x: -w / 2, y: -h / 2, width: w, height: h, rx: 5 * s, class: "env" }, g);
    el("path", { d: "M" + (-w / 2) + " " + (-h / 2) + "L0 " + (h * 0.12) + "L" + (w / 2) + " " + (-h / 2), class: "env-f" }, g);
    var lk = el("g", { transform: "translate(" + (w * 0.34) + " " + (h * 0.3) + ")" }, g);
    el("path", { d: "M" + (-7 * s) + " " + (-4 * s) + "V" + (-10 * s) + "A" + (7 * s) + " " + (7 * s) + " 0 0 1 " + (7 * s) + " " + (-10 * s) + "V" + (-4 * s), class: "lk-s" }, lk);
    el("rect", { x: -10 * s, y: -5 * s, width: 20 * s, height: 16 * s, rx: 3 * s, class: "lk-b" }, lk);
    return g;
  }
  function server(parent) {
    var g = el("g", {}, parent);
    G.wire(g, G.box(G.iso({ ox: SRV[0], oy: SRV[1], k: 1 }), [-45, 0, -45], [90, 90, 90]), { fill: true });
    el("text", { x: SRV[0], y: SRV[1] + 52, class: "lab-fg mid" }, g).textContent = "SERVER";
    return g;
  }
  function routes(parent, cls) {
    var g = el("g", {}, parent);
    el("path", { d: "M" + (YOU[0] + 40) + " " + (YOU[1] - 100) + "L" + (SRV[0] - 70) + " " + (SRV[1] - 20), class: cls || "ln-dim" }, g);
    el("path", { d: "M" + (SRV[0] + 70) + " " + (SRV[1] - 20) + "L" + (FRIEND[0] - 40) + " " + (FRIEND[1] - 100), class: cls || "ln-dim" }, g);
    return g;
  }
  // ticks under your phone: n checks, grey or lit, with a status word
  function ticks(parent, n, word, lit) {
    var g = el("g", {}, parent), x = 150, y = TICKY;
    for (var i = 0; i < n; i++) {
      el("path", { d: "M" + (x + i * 16) + " " + (y - 4) + "l9 10l17 -21", class: lit ? "tk-on" : "tk" }, g);
    }
    el("text", { x: x + 40 + (n - 1) * 16 + 12, y: y + 9, class: "lab-fg" }, g).textContent = word;
    return g;
  }
  // move a node through points: legs = [[point, seconds], ...]
  function travel(tl, node, start, legs, t) {
    var at = t, from = start;
    tl.fromTo(node, { x: from[0], y: from[1], opacity: 0 }, { opacity: 1, duration: 0.1, immediateRender: false }, at);
    legs.forEach(function (leg) {
      tl.fromTo(node, { x: from[0], y: from[1] }, { x: leg[0][0], y: leg[0][1], duration: leg[1], ease: "power1.inOut", immediateRender: false }, at);
      at += leg[1]; from = leg[0];
    });
    return at;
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
  function show(tl, node, t, d) {
    tl.fromTo(node, { opacity: 0 }, { opacity: 1, duration: d || 0.25, immediateRender: false }, t);
  }
  function hide(tl, node, t, d) {
    tl.fromTo(node, { opacity: 1 }, { opacity: 0, duration: d || 0.25, immediateRender: false }, t);
  }
  return { phone: phone, bubble: bubble, envelope: envelope, server: server, routes: routes, ticks: ticks,
    travel: travel, cross: cross, pop: pop, show: show, hide: hide, YOU: YOU, FRIEND: FRIEND, SRV: SRV };
})();
'''

# the shared stage: phones, server, routes (drawn first in every step panel)
STAGE = '''
          var lines = el("g", {}, svg), top = el("g", {}, svg), mv = el("g", {}, svg);
          var rt = WA.routes(lines);
          WA.server(top);
          WA.phone(top, WA.YOU, "YOU");
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): two phones, a server between them; the message never goes straight across.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg);
          var direct = el("path", { d: "M280 1290H800", class: "dash" }, lines);
          var dim = WA.routes(lines), lit = WA.routes(lines, "ln-fg");
          lit.setAttribute("opacity", 0);
          WA.server(top);
          WA.phone(top, WA.YOU, "YOU");
          WA.bubble(top, WA.YOU[0], WA.YOU[1]);
          WA.phone(top, WA.FRIEND, "FRIEND");
          var no = WA.cross(svg, 540, 1290);
          tl.fromTo(no, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.never);
          WA.show(tl, lit, C.route - 0.1, 0.35);
          G.pill(svg, 970, 925, "SIMPLIFIED", { align: "end", size: 22, outline: true, h: 40 });
''')
FR["02-encrypt"] = dict(note="Your phone encrypts the message so only your friend's phone can read it. Not even WhatsApp.", body='''
          var top = el("g", {}, svg);
          var P = [540, 1250];
          el("rect", { x: P[0] - 110, y: P[1] - 150, width: 220, height: 300, rx: 24, class: "ph" }, top);
          el("path", { d: "M" + (P[0] - 18) + " " + (P[1] - 132) + "H" + (P[0] + 18), class: "ph-l" }, top);
          var b = WA.bubble(top, P[0], P[1]);
          var e = WA.envelope(top, 1.5);
          e.setAttribute("transform", "translate(" + P[0] + " " + P[1] + ")");
          tl.fromTo(b, { opacity: 1, scale: 1, transformOrigin: "50% 50%" }, { opacity: 0, scale: 0.7, duration: 0.3, immediateRender: false }, C.encrypts - 0.05);
          tl.fromTo(e, { opacity: 0 }, { opacity: 1, duration: 0.3 }, C.encrypts + 0.1);
          var only = G.pill(svg, 540, 1060, "ONLY THEIR PHONE CAN READ IT", { align: "mid", size: 26 });
          WA.pop(tl, only, C.only - 0.1);
          var not = G.pill(svg, 540, 1462, "NOT EVEN WHATSAPP", { align: "mid", size: 28, outline: true });
          WA.pop(tl, not, C.not - 0.1);
''')
FR["03-send"] = dict(note="It goes up the connection your app keeps open to the server. One grey tick: sent.", body=STAGE + '''
          WA.phone(top, WA.FRIEND, "FRIEND");
          var con = el("path", { d: "M250 1190L470 1120", class: "ln-fg", opacity: 0 }, lines);
          WA.show(tl, con, C.connection - 0.1, 0.3);
          var e = WA.envelope(mv, 1);
          e.setAttribute("opacity", 0);
          WA.travel(tl, e, WA.YOU, [[[WA.SRV[0], WA.SRV[1] - 30], 0.8]], C.connection);
          var t1 = WA.ticks(svg, 1, "SENT", false);
          WA.pop(tl, t1, C.tick - 0.1);
''')
FR["04-hold"] = dict(note="Your friend's phone is offline, so the server holds the encrypted message and waits.", body=STAGE + '''
          var fr = WA.phone(top, WA.FRIEND, "FRIEND"), off = WA.phone(top, WA.FRIEND, "FRIEND", "off");
          off.setAttribute("opacity", 0);
          var e = WA.envelope(mv, 1);
          e.setAttribute("transform", "translate(" + WA.SRV[0] + " " + (WA.SRV[1] - 30) + ")");
          WA.ticks(svg, 1, "SENT", false);
          WA.show(tl, off, C.offline - 0.1, 0.35);
          var ol = G.pill(svg, WA.FRIEND[0], 1060, "OFFLINE", { align: "mid", size: 26, outline: true });
          WA.pop(tl, ol, C.offline);
          var held = G.pill(svg, 540, 1258, "HELD, ENCRYPTED", { align: "mid", size: 26 });
          WA.pop(tl, held, C.holds - 0.1);
''')
FR["05-deliver"] = dict(note="Their phone reconnects, the server passes the message down. Two grey ticks: delivered.", body=STAGE + '''
          var off = WA.phone(top, WA.FRIEND, "FRIEND", "off"), on = WA.phone(top, WA.FRIEND, "FRIEND");
          on.setAttribute("opacity", 0);
          WA.show(tl, on, C.reconnects - 0.1, 0.35);
          WA.hide(tl, off, C.reconnects - 0.1, 0.35);
          var e = WA.envelope(mv, 1);
          e.setAttribute("transform", "translate(" + WA.SRV[0] + " " + (WA.SRV[1] - 30) + ")");
          WA.hide(tl, e, C.passes - 0.05, 0.1);
          var e2 = WA.envelope(mv, 1);
          e2.setAttribute("opacity", 0);
          WA.travel(tl, e2, [WA.SRV[0], WA.SRV[1] - 30], [[WA.FRIEND, 0.8]], C.passes - 0.05);
          var t1 = WA.ticks(svg, 1, "SENT", false), t2 = WA.ticks(svg, 2, "DELIVERED", false);
          t2.setAttribute("opacity", 0);
          WA.hide(tl, t1, C.ticks - 0.2, 0.15);
          WA.pop(tl, t2, C.ticks - 0.05);
''')
FR["06-read"] = dict(note="They open the chat; a read receipt comes back and the ticks turn blue.", body=STAGE + '''
          WA.phone(top, WA.FRIEND, "FRIEND");
          var e = WA.envelope(mv, 1);
          e.setAttribute("transform", "translate(" + WA.FRIEND[0] + " " + WA.FRIEND[1] + ")");
          var b = WA.bubble(top, WA.FRIEND[0], WA.FRIEND[1]);
          b.setAttribute("opacity", 0);
          WA.hide(tl, e, C.open - 0.05, 0.2);
          WA.show(tl, b, C.open + 0.1, 0.3);
          var r = el("g", { opacity: 0 }, mv), ri = el("g", {}, r);
          el("circle", { r: 18, class: "chk-c" }, ri);
          el("path", { d: "M-7 0.5L-2 5.5L7.5 -5", class: "chk-m" }, ri);
          WA.travel(tl, r, WA.FRIEND, [[[WA.SRV[0], WA.SRV[1] - 30], 0.6], [WA.YOU, 0.6]], C.receipt - 0.1);
          WA.hide(tl, r, C.receipt + 1.15, 0.15);
          var t2 = WA.ticks(svg, 2, "DELIVERED", false), t3 = WA.ticks(svg, 2, "READ", true);
          t3.setAttribute("opacity", 0);
          WA.hide(tl, t2, C.blue - 0.25, 0.15);
          WA.pop(tl, t3, C.blue - 0.1);
          var blue = G.pill(svg, 540, 1478, "TWO BLUE TICKS", { align: "mid", size: 26 });
          WA.pop(tl, blue, C.blue);
''')

CSS = '''
.ph { fill: #0b0b0b; stroke: #f2f2f0; stroke-width: 2.6; }
.ph-l { stroke: #8c8c8a; stroke-width: 3; stroke-linecap: round; }
.off .ph { stroke: #6e6e6c; stroke-dasharray: 7 9; }
.off .ph-l { stroke: #3c3c3a; }
.off text { fill: #6e6e6c; }
.bub { fill: #f2f2f0; }
.bub-l { stroke: #050505; stroke-width: 5; stroke-linecap: round; fill: none; }
.env { fill: #f2f2f0; }
.env-f { fill: none; stroke: #050505; stroke-width: 2.6; stroke-linejoin: round; }
.lk-b { fill: #050505; }
.lk-s { fill: none; stroke: #050505; stroke-width: 3; }
.tk { fill: none; stroke: #8c8c8a; stroke-width: 4.5; stroke-linecap: round; stroke-linejoin: round; }
.tk-on { fill: none; stroke: #f2f2f0; stroke-width: 5.5; stroke-linecap: round; stroke-linejoin: round; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"whatsapp": "whatsapp", "never": "never", "straight": "straight", "friend": "friend",
                                  "route": "route"}, {}),
    ("f02-encrypt", "02-encrypt.html", {"encrypts": "encrypts", "only": "only", "read": "read", "not": "not",
                                        "whatsapp": "whatsapp"}, {}),
    ("f03-send", "03-send.html", {"connection": "connection", "open": "open", "servers": "whatsapp's", "tick": "tick",
                                  "sent": "sent"}, {}),
    ("f04-hold", "04-hold.html", {"offline": "offline", "server": "server", "holds": "holds", "waits": "waits"}, {}),
    ("f05-deliver", "05-deliver.html", {"reconnects": "reconnects", "passes": "passes", "ticks": "ticks",
                                        "delivered": "delivered"}, {}),
    ("f06-read", "06-read.html", {"open": "open", "chat": "chat", "receipt": "receipt", "ticks": "ticks",
                                  "blue": "blue"}, {}),
    ("f07-recap", "07-recap.html", {"encrypt": "encrypt", "send": "send", "hold": "hold", "deliver": "deliver",
                                    "deletes": "deletes"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow", "eleven": "eleven"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"whatsapp", "never", "straight", "route"},
    {"encrypts", "only", "read", "not"},
    {"connection", "open", "tick", "sent"},
    {"offline", "holds", "encrypted", "waits"},
    {"reconnects", "ticks", "delivered"},
    {"open", "receipt", "blue"},
    {"encrypt", "send", "hold", "deliver", "deletes"},
    {"save", "follow", "part", "eleven"},
]

EPISODE = "10"
STAGES = ["ENCRYPT", "SEND", "HOLD", "DELIVER", "READ"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
# Step tag per frame (the recap and close share one).
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(STAGES)] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("encrypt", 0), ("send", 1), ("hold", 2), ("deliver", 3)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["ENCRYPT", "SEND", "HOLD", "DELIVER"], ["encrypt", "send", "hold", "deliver"],
            "DELIVERED = DELETED FROM SERVER", "deletes")
write_close(EP, 11, "eleven")
configure_build(EP, CONFIG)
add_css(EP, CSS)
print("ep10 templates written")
