import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css

EP = "sd16-tcp-udp"

SCENE = r'''// Episode 16's picture: a SENDER and a RECEIVER joined by one wire. TCP packets are numbered white
// squares that land in the receiver's buffer row in order; UDP packets are the series' plain cubes.
var TU = (function () {
  var el = G.el;
  var SND = [200, 1310], RCV = [880, 1310], WY = 1268, WX0 = 250, WX1 = 830;
  var SLOT_Y = 1452, SLOTS = [520, 592, 664, 736];

  function box(parent, ox, oy, s, cls) {
    var g = el("g", cls ? { class: cls } : {}, parent);
    G.wire(g, G.box(G.iso({ ox: ox, oy: oy, k: 1 }), [-s / 2, 0, -s / 2], [s, s, s]), { fill: true });
    return g;
  }
  // sender, receiver and the wire between them
  function net(parent) {
    var g = el("g", {}, parent);
    el("path", { d: "M" + WX0 + " " + WY + "H" + WX1, class: "ln" }, g);
    box(g, SND[0], SND[1], 80);
    box(g, RCV[0], RCV[1], 80);
    el("text", { x: SND[0], y: SND[1] + 76, class: "lab-fg mid" }, g).textContent = "SENDER";
    el("text", { x: RCV[0], y: RCV[1] + 76, class: "lab-fg mid" }, g).textContent = "RECEIVER";
    return g;
  }
  // a numbered TCP packet, centred on (0, 0); place it with x/y tweens
  function pkt(parent, n, x, y) {
    var o = el("g", { transform: "translate(" + (x || 0) + " " + (y || 0) + ")" }, parent), g = el("g", {}, o);
    el("rect", { x: -25, y: -25, width: 50, height: 50, rx: 7, class: "pkt" }, g);
    if (n != null) el("text", { x: 0, y: 10, class: "pkt-t" }, g).textContent = n;
    return g;
  }
  function cube(parent) {
    var g = el("g", { opacity: 0 }, parent);
    G.solid(g, G.box(G.iso({ ox: 0, oy: 12, k: 1 }), [-11, 0, -11], [22, 22, 22]));
    return g;
  }
  // the receiver's buffer: four dashed squares under the wire, right side
  function slots(parent, n) {
    var g = el("g", {}, parent);
    SLOTS.slice(0, n || 4).forEach(function (x) {
      el("rect", { x: x - 28, y: SLOT_Y - 28, width: 56, height: 56, rx: 8, class: "slot" }, g);
    });
    return g;
  }
  // send packet node from the sender along the wire, then down into slot k (or to `to`)
  function send(tl, node, k, t, d, to) {
    d = d || 0.9;
    var end = to || [SLOTS[k], SLOT_Y];
    node.setAttribute("opacity", 0);
    tl.fromTo(node, { x: WX0, y: WY, opacity: 0 }, { opacity: 1, duration: 0.08, immediateRender: false }, t);
    // along the wire to above its slot, then straight down into it
    tl.fromTo(node, { x: WX0, y: WY }, { x: end[0], y: WY, duration: d * 0.7, ease: "power1.inOut", immediateRender: false }, t);
    tl.fromTo(node, { x: end[0], y: WY }, { x: end[0], y: end[1], duration: d * 0.3, ease: "power2.out", immediateRender: false }, t + d * 0.7);
    return t + d;
  }
  function cross(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", { opacity: 0 }, g);
    el("circle", { r: 18, class: "x-c" }, i);
    el("path", { d: "M-7 -7L7 7M7 -7L-7 7", class: "x-m" }, i);
    return i;
  }
  // a packet lost halfway: it reaches the middle of the wire, an X appears, it drops and fades
  function lose(tl, parent, node, t, d) {
    d = d || 0.45;
    var x = cross(parent, 540, WY - 52);
    node.setAttribute("opacity", 0);
    tl.fromTo(node, { x: WX0, y: WY, opacity: 0 }, { opacity: 1, duration: 0.08, immediateRender: false }, t);
    tl.fromTo(node, { x: WX0, y: WY }, { x: 540, y: WY, duration: d, ease: "power1.in", immediateRender: false }, t);
    tl.fromTo(node, { y: WY, opacity: 1 }, { y: WY + 80, opacity: 0, duration: 0.5, ease: "power2.in", immediateRender: false }, t + d);
    tl.fromTo(x, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)", immediateRender: false }, t + d);
    return x;
  }
  // a handshake arrow between sender and receiver at height y, with a label pill on it
  function shake(parent, y, dir, label) {
    var g = el("g", {}, parent), a = dir > 0 ? 280 : 800, b = dir > 0 ? 800 : 280;
    g.line = el("path", { d: "M" + a + " " + y + "H" + b, class: "ln-fg" }, g);
    g.head = G.arrowHead(g, b, y, dir > 0 ? 0 : Math.PI);
    g.tag = G.pill(g, 540, y, label, { align: "mid", size: 24, h: 38 });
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
  return { box: box, net: net, pkt: pkt, cube: cube, slots: slots, send: send, cross: cross, lose: lose, shake: shake,
    pop: pop, pulse: pulse, WY: WY, WX0: WX0, SLOTS: SLOTS, SLOT_Y: SLOT_Y };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): packet 2 is lost on the wire; TCP will never skip it.", body='''
          var top = el("g", {}, svg);
          TU.net(top);
          TU.pkt(top, 1, 380, TU.WY);
          var lost = TU.pkt(top, 2, 540, TU.WY + 74);
          lost.setAttribute("opacity", 0.45);
          var x = TU.cross(top, 540, TU.WY - 52);
          x.setAttribute("opacity", 1);
          TU.pkt(top, 3, 700, TU.WY);
          var rule = G.pill(svg, 540, 1110, "TCP: NEVER SKIPS IT", { align: "mid", size: 30, h: 54 });
          TU.pulse(tl, rule, C.never - 0.05);
          TU.pulse(tl, x, C.lost - 0.05, 1.3);
          var call = G.pill(svg, 540, 1462, "VIDEO CALL → USUALLY UDP", { align: "mid", size: 28, outline: true });
          TU.pop(tl, call, C.video - 0.1);
''')
FR["02-connect"] = dict(note="TCP opens a connection first (a three-way handshake), then numbers every packet.", body='''
          var top = el("g", {}, svg), pk = el("g", {}, svg);
          TU.net(top);
          var hs = [TU.shake(svg, 1100, 1, "SYN"), TU.shake(svg, 1150, -1, "SYN-ACK"), TU.shake(svg, 1200, 1, "ACK")];
          hs.forEach(function (h, i) {
            var t = C.connection - 0.15 + i * 0.32;
            G.draw(tl, h.line, t, 0.3);
            tl.fromTo([h.head, h.tag], { opacity: 0 }, { opacity: 1, duration: 0.15 }, t + 0.22);
          });
          var slots = TU.slots(top, 3);
          [1, 2, 3].forEach(function (n, k) {
            TU.send(tl, TU.pkt(pk, n), k, C.numbers - 0.1 + k * 0.32, 0.9);
          });
''')
FR["03-order"] = dict(note="Packets arrive out of order (1, 3, 2); the receiver puts them back in line.", body='''
          var top = el("g", {}, svg), pk = el("g", {}, svg);
          TU.net(top);
          TU.slots(top, 3);
          var p1 = TU.pkt(pk, 1), p3 = TU.pkt(pk, 3), p2 = TU.pkt(pk, 2);
          TU.send(tl, p1, 0, C.arrive - 0.2, 0.8);
          TU.send(tl, p3, 1, C.arrive + 0.15, 0.8);
          TU.send(tl, p2, 2, C.order - 0.1, 0.8);
          var fix = G.pill(svg, 540, 1110, "PUT BACK IN ORDER", { align: "mid", size: 30, h: 54 });
          TU.pop(tl, fix, C.puts - 0.1);
          // the swap: 3 and 2 trade places
          var S = TU.SLOTS, Y = TU.SLOT_Y;
          tl.fromTo(p3, { x: S[1], y: Y }, { x: S[2], y: Y, duration: 0.5, ease: "power2.inOut", immediateRender: false }, C.line - 0.45);
          tl.fromTo(p2, { x: S[2], y: Y }, { x: S[1], y: Y, duration: 0.5, ease: "power2.inOut", immediateRender: false }, C.line - 0.45);
''')
FR["04-resend"] = dict(note="One goes missing: it's sent again, and everything behind it waits.", body='''
          var top = el("g", {}, svg), pk = el("g", {}, svg), fx = el("g", {}, svg);
          TU.net(top);
          TU.slots(top, 4);
          var p1 = TU.pkt(pk, 1), p2 = TU.pkt(pk, 2), p3 = TU.pkt(pk, 3), p4 = TU.pkt(pk, 4);
          // all four leave at once at the start of the panel (never before t = 0); 2 is lost on "missing"
          TU.send(tl, p1, 0, Math.max(0.05, C.missing - 0.9), 0.8);
          TU.lose(tl, fx, p2, Math.max(0.2, C.missing - 0.7), 0.5);
          TU.send(tl, p3, 2, Math.max(0.35, C.missing - 0.5), 0.8);
          TU.send(tl, p4, 3, Math.max(0.5, C.missing - 0.3), 0.8);
          // 3 and 4 have arrived but can't be used yet
          tl.fromTo([p3, p4], { opacity: 1 }, { opacity: 0.35, duration: 0.3, immediateRender: false }, C.missing + 0.45);
          var wait = G.pill(svg, 700, 1392, "WAITING", { align: "mid", size: 24, h: 36, outline: true });
          TU.pop(tl, wait, C.everything - 0.1);
          // the resend: the same packet 2, slower, lands in its slot; then the line moves on
          var r2 = TU.pkt(pk, 2);
          TU.send(tl, r2, 1, C.again - 0.2, Math.max(1.2, C.waits - C.again - 0.15));
          var again = G.pill(svg, 540, 1110, "SENT AGAIN", { align: "mid", size: 30, h: 54 });
          TU.pop(tl, again, C.again - 0.1);
          tl.fromTo([p3, p4], { opacity: 0.35 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.waits - 0.05);
          tl.fromTo(wait, { opacity: 1 }, { opacity: 0, duration: 0.25, immediateRender: false }, C.waits - 0.05);
''')
FR["05-udp"] = dict(note="UDP skips all of that: no connection, no numbers, no resend. It just fires packets.", body='''
          var top = el("g", {}, svg), pk = el("g", {}, svg), fx = el("g", {}, svg);
          TU.net(top);
          var none = G.pill(svg, 540, 1110, "NO CONNECTION · NO RESEND", { align: "mid", size: 30, h: 54 });
          TU.pop(tl, none, C.no - 0.1);
          // a quick stream of plain packets; the third one is lost and simply gone
          for (var k = 0; k < 6; k++) {
            var c = TU.cube(pk), t = C.fires - 0.25 + k * 0.17;
            if (k === 2) { TU.lose(tl, fx, c, t, 0.35); continue; }
            tl.fromTo(c, { x: TU.WX0, y: TU.WY - 12, opacity: 0 }, { opacity: 1, duration: 0.06, immediateRender: false }, t);
            tl.fromTo(c, { x: TU.WX0, y: TU.WY - 12 }, { x: 810, y: TU.WY - 12, duration: 0.6, ease: "power1.in", immediateRender: false }, t);
            tl.fromTo(c, { opacity: 1 }, { opacity: 0, duration: 0.08, immediateRender: false }, t + 0.56);
          }
          var gone = G.pill(svg, 540, 1462, "LOST? GONE.", { align: "mid", size: 28, outline: true });
          TU.pop(tl, gone, C.fires + 0.45);
''')
FR["06-pick"] = dict(note="Live call: a late packet is useless, so UDP. A file or a web page needs every byte: TCP.", css='''        .ct { font: 600 40px "Geist Mono", monospace; fill: #f2f2f0; text-anchor: middle; letter-spacing: 0.02em; }
        .cs { font: 500 24px "Geist Mono", monospace; fill: #8c8c8a; text-anchor: middle; letter-spacing: 0.08em; }
''', body='''
          function card(x, title, sub, answer) {
            var g = el("g", {}, svg);
            el("rect", { x: x, y: 1090, width: 380, height: 330, rx: 14, class: "card" }, g);
            el("text", { x: x + 190, y: 1180, class: "ct" }, g).textContent = title;
            el("text", { x: x + 190, y: 1228, class: "cs" }, g).textContent = sub;
            var a = G.pill(g, x + 190, 1330, answer, { align: "mid", size: 44, h: 76, pad: 26 });
            return { g: g, a: a };
          }
          var L = card(130, "LIVE CALL", "LATE = USELESS", "UDP");
          var R = card(570, "FILE / PAGE", "EVERY BYTE MATTERS", "TCP");
          TU.pop(tl, L.g, C.live - 0.15);
          tl.fromTo(L.a, { opacity: 0, scale: 0.6, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }, C.udp - 0.1);
          TU.pop(tl, R.g, C.file - 0.15);
          tl.fromTo(R.a, { opacity: 0, scale: 0.6, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }, C.tcp - 0.1);
''')

CSS = '''
.pkt { fill: #f2f2f0; }
.pkt-t { font: 600 28px "Geist Mono", monospace; fill: #050505; text-anchor: middle; }
.slot { fill: none; stroke: #4a4a48; stroke-width: 2; stroke-dasharray: 6 6; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"never": "never", "lost": "lost", "video": "video", "avoids": "avoids"}, {}),
    ("f02-connect", "02-connect.html", {"opens": "opens", "connection": "connection", "numbers": "numbers",
                                        "sends": "sends"}, {}),
    ("f03-order", "03-order.html", {"arrive": "arrive", "order": "order", "puts": "puts", "line": "line"}, {}),
    ("f04-resend", "04-resend.html", {"missing": "missing", "again": "again", "everything": "everything",
                                      "waits": "waits"}, {}),
    ("f05-udp", "05-udp.html", {"udp": "udp", "no": "no", "resend": "resend", "fires": "fires"}, {}),
    ("f06-pick", "06-pick.html", {"live": "live", "late": "late", "udp": "udp", "file": "file", "byte": "byte",
                                  "tcp": "tcp"}, {}),
    ("f07-recap", "07-recap.html", {"ordered": "ordered", "fast": "fast", "costs": "costs"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "seventeen": "seventeen"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"tcp", "never", "lost", "packet", "video", "avoids"},
    {"connection", "numbers", "packet"},
    {"order", "receiver", "line"},
    {"missing", "again", "waits"},
    {"udp", "connection", "numbers", "resend", "fires"},
    {"live", "late", "useless", "udp", "file", "byte", "tcp"},
    {"ordered", "reliable", "fast", "forgetful", "costs"},
    {"save", "follow", "part", "seventeen"},
]

EPISODE = "16"
STAGES = ["CONNECT", "ORDER", "RESEND", "UDP", "PICK"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
# Step tag per frame (the recap and close share one).
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in
                           enumerate(["TCP CONNECTS", "TCP ORDERS", "TCP RESENDS", "UDP FIRES", "PICK ONE"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("ordered", 1), ("fast", 3)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["TCP: ORDERED, RELIABLE", "UDP: FAST, FORGETFUL"], ["ordered", "fast"],
            "WHAT DOES A LATE PACKET COST?", "costs")
write_close(EP, 17, "seventeen")
configure_build(EP, CONFIG)
add_css(EP, CSS)
print("ep16 templates written")
