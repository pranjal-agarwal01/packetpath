import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css

EP = "sd13-quiz-page-load"

SCENE = r'''// Episode 13 (quiz): five shuffled step cards and five numbered slots. Each step slides one card into its
// slot as its name is said; cards already placed stay dim in their slots, the rest wait dim where they lay.
var QZ = (function () {
  var el = G.el;
  var ORDER = ["DNS", "TCP", "TLS", "HTTP", "RENDER"];
  // where each card lies in the shuffled pile: x, y, rotation
  var PILE = { TLS: [262, 1068, -6], RENDER: [528, 1056, 4], DNS: [800, 1078, -4], HTTP: [392, 1182, 5], TCP: [668, 1190, -5] };
  var SY = 1388, SX = [204, 372, 540, 708, 876], CW = 150, CH = 80;

  function card(parent, name, cls) {
    var g = el("g", {}, parent);
    el("rect", { x: -CW / 2, y: -CH / 2, width: CW, height: CH, rx: 12, class: cls || "qc" }, g);
    var t = el("text", { x: 0, y: 11, class: "mono-fg mid" }, g);
    t.setAttribute("style", "font-size:30px");
    t.textContent = name;
    return g;
  }
  function at(g, x, y, r) {
    g.setAttribute("transform", "translate(" + x + " " + y + ")" + (r ? " rotate(" + r + ")" : ""));
    return g;
  }
  function slots(parent) {
    var g = el("g", {}, parent);
    SX.forEach(function (x, i) {
      el("rect", { x: x - CW / 2 - 6, y: SY - CH / 2 - 6, width: CW + 12, height: CH + 12, rx: 14, class: "slot" }, g);
      var n = el("text", { x: x, y: SY + CH / 2 + 46, class: "lab mid" }, g);
      n.textContent = String(i + 1);
    });
    return g;
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.38, ease: "power3.out" }, t);
  }
  function pulse(tl, node, t, s) {
    s = s || 1.1;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  // the hook: every card in the pile, bright, over the empty slots
  function pile(parent) {
    var g = el("g", {}, parent);
    ORDER.forEach(function (name) { var p = PILE[name]; at(card(g, name), p[0], p[1], p[2]); });
    return g;
  }
  // step k: cards before k placed (dim), card k slides from the pile into slot k on tMove, the rest wait dim
  function step(tl, svg, k, tMove) {
    var base = el("g", {}, svg), mov = el("g", {}, svg);
    slots(base);
    ORDER.forEach(function (name, i) {
      if (i < k) at(card(base, name, "qc-done"), SX[i], SY).setAttribute("opacity", 0.62);
      if (i > k) { var p = PILE[name]; at(card(base, name, "qc-wait"), p[0], p[1], p[2]).setAttribute("opacity", 0.46); }
    });
    var p = PILE[ORDER[k]], c = card(mov, ORDER[k]);
    tl.fromTo(c, { x: p[0], y: p[1], rotation: p[2], transformOrigin: "50% 50%" },
      { x: SX[k], y: SY, rotation: 0, duration: 0.75, ease: "power2.inOut" }, tMove);
    return c;
  }
  return { ORDER: ORDER, PILE: PILE, SX: SX, SY: SY, card: card, at: at, slots: slots, pile: pile, step: step,
    pop: pop, pulse: pulse };
})();
'''

WHY = [  # frame, card index, cue the card moves on, reason pill, cue the pill lands on, note
    ("02-dns", 0, "dns", "FIND THE IP", "finds", "One: DNS. Find the server's IP address before anything else."),
    ("03-tcp", 1, "tcp", "3-WAY HANDSHAKE", "shake", "Two: TCP. A three-message handshake opens the connection."),
    ("04-tls", 2, "tls", "AGREE ON KEYS", "agree", "Three: TLS. Agree on keys; everything after is encrypted."),
    ("05-http", 3, "http", "ASK FOR THE PAGE", "request", "Four: HTTP. Only now does the browser ask for the page."),
    ("06-render", 4, "render", "DRAW IT ON SCREEN", "pixels", "Five: render. The HTML becomes pixels on your screen."),
]

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): five shuffled step cards over five empty slots. Order them.", body='''
          QZ.slots(svg);
          QZ.pile(svg);
          var ask = G.pill(svg, 540, 1284, "PUT THEM IN ORDER", { align: "mid", size: 26 });
          QZ.pulse(tl, ask, C.order - 0.05, 1.1);
''')
for name, k, move, why, cue, note in WHY:
    FR[name] = dict(note=note, body='''
          var c = QZ.step(tl, svg, %d, C.%s - 0.15);
          var why = G.pill(svg, 540, 1284, "%s", { align: "mid", size: 26 });
          QZ.pop(tl, why, C.%s - 0.1);
''' % (k, move, why, cue))

CSS = '''
.qc { fill: #0b0b0b; stroke: #f2f2f0; stroke-width: 2.6; }
.qc-done { fill: #0b0b0b; stroke: #c9c9c7; stroke-width: 2.4; }
.qc-wait { fill: #0b0b0b; stroke: #8c8c8a; stroke-width: 2.4; }
.slot { fill: none; stroke: #4a4a48; stroke-width: 2.2; stroke-dasharray: 6 8; }
.slot-n { font: 600 40px "Geist Mono", monospace; fill: #3c3c3a; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"steps": "steps", "order": "order", "before": "before", "peeking": "peeking"}, {}),
    ("f02-dns", "02-dns.html", {"dns": "dns", "browser": "browser", "connect": "connect", "finds": "finds",
                                "ip": "ip"}, {}),
    ("f03-tcp", "03-tcp.html", {"tcp": "tcp", "shake": "shake", "three": "three", "connection": "connection"}, {}),
    ("f04-tls", "04-tls.html", {"tls": "tls", "agree": "agree", "keys": "keys", "encrypted": "encrypted"}, {}),
    ("f05-http", "05-http.html", {"http": "http", "only": "only", "request": "request", "page": "page"}, {}),
    ("f06-render", "06-render.html", {"render": "render", "html": "html", "pixels": "pixels", "screen": "screen"}, {}),
    ("f07-recap", "07-recap.html", {"dns": "dns", "tcp": "tcp", "tls": "tls", "http": "http", "render": "render",
                                    "five": "five"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "fourteen": "fourteen"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"five", "steps", "order", "peeking"},
    {"one", "dns", "ip", "address"},
    {"two", "tcp", "shake", "hands", "three"},
    {"three", "tls", "keys", "encrypted"},
    {"four", "http", "request", "page"},
    {"five", "render", "html", "pixels"},
    {"dns", "tcp", "tls", "http", "render", "five"},
    {"save", "follow", "part", "fourteen"},
]

EPISODE = "13"
STAGES = ["DNS", "TCP", "TLS", "HTTP", "RENDER"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = True  # quiz: the strip shows "?" until each stage lights, so frame 1 doesn't give the answer away
# Step tag per frame (the recap and close share one); quiz steps carry no name.
TAGS = ["THE QUESTION"] + ["STEP 0%d" % (k + 1) for k in range(5)] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("dns", 0), ("tcp", 1), ("tls", 2), ("http", 3), ("render", 4)]  # spoken name -> stage
'''

ep = EPS / EP
(ep / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["DNS", "TCP", "TLS", "HTTP", "RENDER"], ["dns", "tcp", "tls", "http", "render"],
            "ALL FIVE IN ORDER?", "five")
# five recap rows: tighten the spacing so the last row clears the summary pill
rp = ep / "src" / "frames" / "07-recap.tpl"
s = rp.read_text(encoding="utf-8")
for a, b in [("var y = 1060 + i * 90", "var y = 1050 + i * 80"), ('M" + X + " 1000V1430', 'M" + X + " 990V1380'),
             ("G.pill(svg, 540, 1460,", "G.pill(svg, 540, 1466,")]:
    assert a in s, a
    s = s.replace(a, b)
rp.write_text(s, encoding="utf-8")
write_close(EP, 14, "fourteen")
configure_build(EP, CONFIG)
add_css(EP, CSS)

# quiz: hide the strip labels until lit (this episode's chrome and build only; idempotent)
cp = ep / "src" / "chrome.tpl"
s = cp.read_text(encoding="utf-8")
s = s.replace("t0.textContent = CUES.stages[k];", 't0.textContent = CUES.hide ? "?" : CUES.stages[k];')
cp.write_text(s, encoding="utf-8")
bp = ep / "tools" / "build.py"
s = bp.read_text(encoding="utf-8")
if '"hide": HIDE' not in s:
    assert '"episode": EPISODE,' in s
    s = s.replace('"episode": EPISODE,', '"episode": EPISODE,\n        "hide": HIDE,')
bp.write_text(s, encoding="utf-8")
print("ep13 templates written")
