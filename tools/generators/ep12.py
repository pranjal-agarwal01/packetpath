import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css

EP = "sd12-upi"

SCENE = r'''// Episode 12's pictures (simplified, from public descriptions of UPI): your phone, the banks that hold the
// money, and NPCI's switch in the middle. The app only carries messages; the banks move the money.
var UP = (function () {
  var el = G.el;

  function txt(parent, x, y, s, cls, o) {
    o = o || {};
    var t = el("text", { x: x, y: y, class: cls + (o.mid ? " mid" : "") }, parent);
    if (o.size) t.setAttribute("style", "font-size:" + o.size + "px");
    t.textContent = s;
    return t;
  }
  function card(parent, cx, cy, w, h, s, o) {
    o = o || {};
    var g = el("g", {}, parent), size = o.size || 28;
    el("rect", { x: cx - w / 2, y: cy - h / 2, width: w, height: h, rx: o.rx || 12, class: o.cls || "card-fg" }, g);
    g.t = txt(g, cx + (o.dx || 0), cy + size * 0.36, s, o.tcls || "mono-fg", { size: size, mid: true });
    return g;
  }
  function seg(parent, a, b, cls) {
    return el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: cls || "ln-dim" }, parent);
  }
  // a bank: a classical building; (cx, by) is the middle of its base
  function bank(parent, cx, by, label, coin) {
    var g = el("g", {}, parent);
    el("path", { d: "M" + (cx - 66) + " " + (by - 74) + "L" + cx + " " + (by - 116) + "L" + (cx + 66) + " " + (by - 74) + "Z", class: "bank" }, g);
    el("rect", { x: cx - 60, y: by - 70, width: 120, height: 10, class: "bank" }, g);
    [-38, -13, 13, 38].forEach(function (d) {
      el("path", { d: "M" + (cx + d) + " " + (by - 56) + "V" + (by - 12), class: "bank-c" }, g);
    });
    el("rect", { x: cx - 70, y: by - 10, width: 140, height: 12, class: "bank" }, g);
    if (coin) el("circle", { cx: cx, cy: by - 88, r: 9, class: "fg" }, g);
    if (label) txt(g, cx, by + 44, label, "lab-fg", { mid: true });
    return g;
  }
  // NPCI's switch: a hexagon with its name
  function hub(parent, cx, cy) {
    var g = el("g", {}, parent), r = 74, d = "";
    for (var k = 0; k < 6; k++) {
      var a = Math.PI / 6 + k * Math.PI / 3;
      d += (k ? "L" : "M") + (cx + r * Math.cos(a)).toFixed(1) + " " + (cy + r * Math.sin(a)).toFixed(1);
    }
    el("path", { d: d + "Z", class: "card-fg" }, g);
    txt(g, cx, cy + 11, "NPCI", "mono-fg", { size: 32, mid: true });
    return g;
  }
  // a phone with the UPI app open
  function phone(parent, cx, cy, label) {
    var g = el("g", {}, parent), w = 128, h = 210;
    el("rect", { x: cx - w / 2, y: cy - h / 2, width: w, height: h, rx: 20, class: "card-fg" }, g);
    el("path", { d: "M" + (cx - 16) + " " + (cy - h / 2 + 16) + "H" + (cx + 16), class: "ln" }, g);
    txt(g, cx, cy - 18, "UPI", "mono-fg", { size: 28, mid: true });
    el("rect", { x: cx - 38, y: cy + 22, width: 76, height: 34, rx: 7, class: "pill" }, g);
    txt(g, cx, cy + 47, "PAY", "pill-t", { size: 22, mid: true });
    if (label) txt(g, cx, cy + h / 2 + 40, label, "lab-fg", { mid: true });
    return g;
  }
  // a padlocked PIN chip
  function pin(parent, cx, cy) {
    var g = el("g", {}, parent);
    el("rect", { x: cx - 112, y: cy - 30, width: 224, height: 60, rx: 10, class: "card-fg" }, g);
    el("rect", { x: cx - 94, y: cy - 8, width: 28, height: 22, rx: 4, class: "fg" }, g);
    el("path", { d: "M" + (cx - 88) + " " + (cy - 8) + "V" + (cy - 15) + "A8 8 0 0 1 " + (cx - 72) + " " + (cy - 15) + "V" + (cy - 8), class: "ln-fg" }, g);
    txt(g, cx + 22, cy + 10, "PIN ••••", "mono-fg", { size: 28, mid: true });
    return g;
  }
  // a tick in a white disc (drawn, not a glyph)
  function tick(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", {}, g);
    el("circle", { r: 18, class: "chk-c" }, i);
    el("path", { d: "M-8 0.5L-2.5 6L8.5 -5.5", class: "chk-m" }, i);
    return i;
  }
  function packet(parent) {
    var g = el("g", { opacity: 0 }, parent);
    G.solid(g, G.box(G.iso({ ox: 0, oy: 10, k: 1 }), [-10, 0, -10], [20, 20, 20]));
    return g;
  }
  function travel(tl, parent, start, legs, t, node) {
    var p = node || packet(parent), at = t, from = start;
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
  function popTick(tl, node, t) {
    tl.fromTo(node, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }, t);
  }
  return { txt: txt, card: card, seg: seg, bank: bank, hub: hub, phone: phone, pin: pin, tick: tick, packet: packet,
    travel: travel, pop: pop, pulse: pulse, popTick: popTick };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): your phone, and the two banks that actually hold the money.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg);
          UP.seg(lines, [262, 1250], [480, 1250], "dash");
          UP.seg(lines, [640, 1250], [770, 1250], "dash");
          UP.phone(top, 190, 1250, "YOU");
          UP.bank(top, 560, 1310, "YOUR BANK", true);
          UP.bank(top, 850, 1310, "THEIR BANK", true);
          G.pill(svg, 970, 925, "SIMPLIFIED", { align: "end", size: 22, outline: true, h: 40 });
          var never = G.pill(svg, 540, 1450, "THE APP NEVER HOLDS IT", { align: "mid", size: 28 });
          var money = G.pill(svg, 705, 1092, "THE MONEY IS HERE", { align: "mid", size: 24, outline: true, h: 42 });
          UP.pulse(tl, never, C.never - 0.05, 1.08);
          UP.pulse(tl, money, C.does - 0.1, 1.08);
''')
FR["02-request"] = dict(note="The app sends the request through its bank to NPCI, which runs UPI.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          UP.seg(lines, [258, 1256], [470, 1256], "ln-dim");
          UP.seg(lines, [632, 1256], [744, 1256], "ln-dim");
          var ph = UP.phone(top, 190, 1256, "YOU");
          var bk = UP.bank(top, 550, 1316, "APP'S BANK");
          var hb = UP.hub(top, 830, 1256);
          var to = UP.card(top, 222, 1086, 224, 56, "TO friend@bank", { size: 22, cls: "card" });
          var runs = G.pill(svg, 830, 1380, "NPCI RUNS UPI", { align: "mid", size: 26 });
          UP.pop(tl, ph, C.pay - 0.3);
          UP.pop(tl, to, C.pay);
          UP.pop(tl, bk, C.bank - 0.35);
          var t = UP.travel(tl, req, [258, 1256], [[[470, 1256], 0.45]], C.request - 0.05);
          UP.pop(tl, hb, C.npci - 0.35);
          UP.travel(tl, req, [632, 1256], [[[750, 1256], 0.35]], Math.max(t + 0.1, C.npci - 0.25));
          UP.pop(tl, runs, C.runs - 0.05);
''')
FR["03-lookup"] = dict(note="NPCI finds which bank account the UPI ID points to.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          UP.seg(lines, [356, 1256], [482, 1256], "ln-dim");
          var out = UP.seg(lines, [638, 1256], [762, 1256], "ln-fg");
          var id = UP.card(top, 236, 1256, 240, 64, "friend@bank", { size: 26 });
          UP.txt(top, 236, 1330, "UPI ID", "lab", { mid: true });
          var hb = UP.hub(top, 560, 1256);
          var bk = UP.bank(top, 850, 1316, "THEIR BANK");
          var ac = UP.card(top, 850, 1430, 220, 52, "A/C FOUND", { size: 24, cls: "card" });
          UP.pop(tl, id, C.npci - 0.3);
          UP.travel(tl, req, [356, 1256], [[[486, 1256], 0.4]], C.finds - 0.1);
          UP.pulse(tl, hb, C.bank - 0.05, 1.08);
          tl.fromTo(out, { opacity: 0 }, { opacity: 1, duration: 0.3 }, C.points - 0.2);
          UP.pop(tl, bk, C.account - 0.2);
          UP.pop(tl, ac, C.points);
''')
FR["04-debit"] = dict(note="Your PIN goes, encrypted, to your own bank, which checks it and debits you.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), mov = el("g", {}, svg);
          UP.seg(lines, [262, 1256], [770, 1256], "ln-dim");
          UP.phone(top, 190, 1256, "YOU");
          var bk = UP.bank(top, 850, 1316, "YOUR BANK");
          var pn = UP.pin(mov, 0, 0);
          tl.fromTo(pn, { x: 420, y: 1160, opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: true }, C.pin - 0.2);
          tl.fromTo(pn, { x: 420, y: 1160 }, { x: 640, y: 1160, duration: 0.8, ease: "power1.inOut", immediateRender: false }, C.goes);
          var enc = G.pill(svg, 420, 1086, "ENCRYPTED", { align: "mid", size: 24, outline: true, h: 42 });
          UP.pop(tl, enc, C.encrypted - 0.1);
          var ok = UP.tick(svg, 930, 1176);
          UP.popTick(tl, ok, C.checks - 0.05);
          var deb = G.pill(svg, 850, 1440, "− INR 500", { align: "mid", size: 30 });
          UP.pop(tl, deb, C.debits - 0.05);
          UP.txt(svg, 850, 1494, "EXAMPLE", "lab", { mid: true, size: 22 }).setAttribute("opacity", 0.8);
''')
FR["05-credit"] = dict(note="NPCI tells the receiver's bank to credit them; both of you get a confirmation.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          UP.seg(lines, [438, 1236], [680, 1236], "ln-dim");
          var hb = UP.hub(top, 360, 1236);
          var bk = UP.bank(top, 760, 1296, "THEIR BANK");
          UP.travel(tl, req, [438, 1236], [[[684, 1236], 0.5]], C.tells - 0.1);
          var cr = G.pill(svg, 760, 1092, "+ INR 500", { align: "mid", size: 30 });
          UP.pop(tl, cr, C.credit - 0.05);
          var row = el("g", {}, svg);
          [[380, "YOU"], [700, "FRIEND"]].forEach(function (p, k) {
            var g = el("g", {}, row);
            el("rect", { x: p[0] - 110, y: 1408, width: 220, height: 64, rx: 10, class: "card" }, g);
            UP.txt(g, p[0] + 24, 1450, p[1], "lab-fg", { mid: true });
            UP.tick(g, p[0] - 74, 1440);
            UP.pop(tl, g, C.confirmation - 0.25 + k * 0.12);
          });
''')
FR["06-settle"] = dict(note="Behind the scenes the banks settle the totals with each other later, in batches.", css='''        .batch { fill: #0b0b0b; stroke: #c9c9c7; stroke-width: 2.4; }
''', body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), mov = el("g", {}, svg);
          UP.seg(lines, [370, 1256], [700, 1256], "dash");
          var a = UP.bank(top, 270, 1316, "YOUR BANK");
          var b = UP.bank(top, 810, 1316, "THEIR BANK");
          var stack = el("g", {}, mov);
          [2, 1, 0].forEach(function (k) {
            el("rect", { x: -44 + k * 7, y: -30 - k * 7, width: 88, height: 54, rx: 7, class: "batch" }, stack);
          });
          UP.txt(stack, 7, 2, "NET", "mono-fg", { size: 22, mid: true });
          tl.fromTo(stack, { x: 420, y: 1240, opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: true }, C.settle - 0.3);
          tl.fromTo(stack, { x: 420, y: 1240 }, { x: 660, y: 1240, duration: 1.2, ease: "power1.inOut", immediateRender: false }, C.totals - 0.1);
          var later = G.pill(svg, 540, 1440, "NET TOTALS, LATER, IN BATCHES", { align: "mid", size: 26 });
          UP.pop(tl, later, C.later - 0.1);
''')

CSS = '''
.bank { fill: #0b0b0b; stroke: #f2f2f0; stroke-width: 2.8; stroke-linejoin: round; }
.bank-c { stroke: #c9c9c7; stroke-width: 5; stroke-linecap: round; fill: none; }
.batch { fill: #0b0b0b; stroke: #c9c9c7; stroke-width: 2.4; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"never": "never", "touches": "touches", "money": "money", "does": "does"}, {}),
    ("f02-request", "02-request.html", {"pay": "pay", "sends": "sends", "request": "request", "bank": "bank",
                                        "npci": "npci", "runs": "runs"}, {}),
    ("f03-lookup", "03-lookup.html", {"npci": "npci", "finds": "finds", "bank": "bank", "account": "account",
                                      "points": "points"}, {}),
    ("f04-debit", "04-debit.html", {"pin": "pin", "goes": "goes", "encrypted": "encrypted", "checks": "checks",
                                    "debits": "debits"}, {}),
    ("f05-credit", "05-credit.html", {"npci": "npci", "tells": "tells", "credit": "credit",
                                      "confirmation": "confirmation"}, {}),
    ("f06-settle", "06-settle.html", {"banks": "banks", "settle": "settle", "totals": "totals", "later": "later",
                                      "batches": "batches"}, {}),
    ("f07-recap", "07-recap.html", {"request": "request", "look": "look", "debit": "debit", "credit": "credit",
                                    "carries": "carries"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "thirteen": "thirteen"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"upi", "never", "money"},
    {"request", "bank", "npci"},
    {"npci", "bank", "account", "upi"},
    {"pin", "bank", "encrypted", "debits"},
    {"npci", "credit", "confirmation"},
    {"banks", "settle", "later", "batches"},
    {"request", "look", "debit", "credit", "carries"},
    {"save", "follow", "part", "thirteen"},
]

EPISODE = "12"
STAGES = ["REQUEST", "LOOK UP", "DEBIT", "CREDIT", "SETTLE"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
# Step tag per frame (the recap and close share one).
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(STAGES)] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("request", 0), ("look", 1), ("debit", 2), ("credit", 3)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["REQUEST", "LOOK UP", "DEBIT", "CREDIT"], ["request", "look", "debit", "credit"],
            "YOUR APP JUST CARRIES THE MESSAGE", "carries")
write_close(EP, 13, "thirteen")
configure_build(EP, CONFIG)
add_css(EP, CSS)
print("ep12 templates written")
