import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css

EP = "sd19-cascading-failure"

SCENE = r'''// Episode 19's picture: services as cards in a row (CALLER -> A -> B). A slow service is drawn dashed;
// requests that wait stack up above the card that holds them.
var CF = (function () {
  var el = G.el, Y = 1250, W = 170, H = 120;

  // a service card; g.ok / g.dead switch between solid and dashed (slow)
  function svc(parent, x, name, size) {
    var g = el("g", {}, parent);
    var ok = el("rect", { x: x - W / 2, y: Y - H / 2, width: W, height: H, rx: 14, class: "card-fg" }, g);
    var dead = el("rect", { x: x - W / 2, y: Y - H / 2, width: W, height: H, rx: 14, class: "svc-dead", opacity: 0 }, g);
    var t = el("text", { x: x, y: Y + (size || 46) * 0.36, class: "svc-t" }, g);
    if (size) t.setAttribute("style", "font-size:" + size + "px");
    t.textContent = name;
    g.ok = ok; g.dead = dead; g.t = t; g.x = x;
    return g;
  }
  function slowNow(s) { s.ok.setAttribute("opacity", 0); s.dead.setAttribute("opacity", 1); s.t.setAttribute("opacity", 0.6); }
  function goSlow(tl, s, t) {
    tl.fromTo(s.ok, { opacity: 1 }, { opacity: 0, duration: 0.35, immediateRender: false }, t);
    tl.fromTo(s.dead, { opacity: 0 }, { opacity: 1, duration: 0.35, immediateRender: false }, t);
    tl.fromTo(s.t, { opacity: 1 }, { opacity: 0.6, duration: 0.35, immediateRender: false }, t);
  }
  // a link from card a to card b, arrow head at b
  function link(parent, a, b, cls) {
    var g = el("g", {}, parent), x0 = a.x + W / 2 + 10, x1 = b.x - W / 2 - 12;
    el("path", { d: "M" + x0 + " " + Y + "H" + x1, class: cls || "ln" }, g);
    G.arrowHead(g, x1, Y, 0, cls || "ln");
    g.x0 = x0; g.x1 = x1;
    return g;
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
  // waiting requests stacked above a card; returns the chips (bottom first)
  function pile(parent, x, n) {
    var out = [];
    for (var k = 0; k < n; k++) {
      var c = el("g", { opacity: 0 }, parent);
      el("rect", { x: x - 34, y: Y - H / 2 - 40 - k * 30, width: 68, height: 22, rx: 6, class: "chip" }, c);
      out.push(c);
    }
    return out;
  }
  function stack(tl, chips, t, gap) {
    chips.forEach(function (c, k) {
      tl.fromTo(c, { opacity: 0, y: -24 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out", immediateRender: false }, t + k * (gap || 0.16));
    });
  }
  function cross(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", { opacity: 0 }, g);
    el("circle", { r: 16, class: "x-c" }, i);
    el("path", { d: "M-6 -6L6 6M6 -6L-6 6", class: "x-m" }, i);
    return i;
  }
  function popX(tl, node, t) {
    tl.fromTo(node, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)", immediateRender: false }, t);
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, t);
  }
  return { Y: Y, W: W, H: H, svc: svc, slowNow: slowNow, goSlow: goSlow, link: link, packet: packet, travel: travel,
    pile: pile, stack: stack, cross: cross, popX: popX, pop: pop };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): CALLER -> A -> B, B already slow; on 'fail' the slowness climbs to every card.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg);
          var c = CF.svc(top, 230, "CALLER", 30), a = CF.svc(top, 540, "A"), b = CF.svc(top, 850, "B");
          CF.link(lines, c, a); CF.link(lines, a, b);
          CF.slowNow(b);
          var one = G.pill(svg, 540, 1080, "ONE SLOW SERVICE", { align: "mid", size: 30, h: 54 });
          tl.fromTo(one, { scale: 1, transformOrigin: "50% 50%" }, { scale: 1.08, duration: 0.15, ease: "power2.out", immediateRender: false }, C.slower);
          tl.fromTo(one, { scale: 1.08, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, C.slower + 0.15);
          // the slowness climbs back up the chain, right to left
          CF.goSlow(tl, a, C.whole - 0.1);
          CF.goSlow(tl, c, C.whole + 0.25);
          var down = G.pill(svg, 540, 1440, "WHOLE SYSTEM DOWN", { align: "mid", size: 28, outline: true });
          CF.pop(tl, down, C.fail - 0.05);
''')
FR["02-slow"] = dict(note="A calls B; then B takes five seconds per answer instead of fifty milliseconds.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var a = CF.svc(top, 330, "A"), b = CF.svc(top, 750, "B");
          var l = CF.link(lines, a, b);
          // a normal, quick round trip
          CF.travel(tl, req, [l.x0, CF.Y], [[[l.x1, CF.Y], 0.3], [[l.x0, CF.Y], 0.3]], C.calls - 0.05);
          CF.goSlow(tl, b, C.starts - 0.1);
          var five = G.pill(svg, 540, 1080, "5 SECONDS PER ANSWER", { align: "mid", size: 28 });
          CF.pop(tl, five, C.five - 0.05);
          var ex = el("text", { x: 540, y: 1136, class: "lab mid ex" }, svg);
          ex.textContent = "EXAMPLE NUMBERS";
          CF.pop(tl, ex, C.five + 0.2);
          // the slow trip: the packet crawls to B
          CF.travel(tl, req, [l.x0, CF.Y], [[[l.x1, CF.Y], 1.6]], C.five + 0.1);
          var was = G.pill(svg, 540, 1440, "NORMALLY 50 ms", { align: "mid", size: 28, outline: true });
          CF.pop(tl, was, C.fifty - 0.05);
''')
FR["03-pile"] = dict(note="A's requests pile up waiting on B, until A runs out of threads and connections.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg);
          var a = CF.svc(top, 330, "A"), b = CF.svc(top, 750, "B");
          CF.link(lines, a, b);
          CF.slowNow(b);
          var chips = CF.pile(svg, 330, 5);
          CF.stack(tl, chips, C.pile - 0.15, Math.max(0.14, (C.until - C.pile) / 5));
          var wait = el("text", { x: 420, y: 1110, class: "lab" }, svg);
          wait.textContent = "WAITING";
          CF.pop(tl, wait, C.waiting - 0.05);
          // A's thread pool fills to the top
          var bar = el("g", {}, svg);
          el("text", { x: 190, y: 1392, class: "lab" }, bar).textContent = "A'S THREADS";
          el("rect", { x: 190, y: 1410, width: 560, height: 22, rx: 11, class: "trk" }, bar);
          var f = el("rect", { x: 190, y: 1410, width: 120, height: 22, rx: 11, class: "trk-f" }, bar);
          var full = el("text", { x: 770, y: 1429, class: "lab-fg" }, bar);
          full.textContent = "FULL";
          tl.fromTo(bar, { opacity: 0 }, { opacity: 1, duration: 0.3 }, C.threads - 0.5);
          tl.fromTo(f, { attr: { width: 120 } }, { attr: { width: 560 }, duration: 0.9, ease: "power2.inOut", immediateRender: false }, C.threads - 0.3);
          tl.fromTo(full, { opacity: 0 }, { opacity: 1, duration: 0.25 }, C.connections - 0.05);
''')
FR["04-spread"] = dict(note="Now A is slow too, so whatever calls A piles up: the failure climbs.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg);
          var c = CF.svc(top, 230, "CALLER", 30), a = CF.svc(top, 540, "A"), b = CF.svc(top, 850, "B");
          CF.link(lines, c, a); CF.link(lines, a, b);
          CF.slowNow(b);
          CF.goSlow(tl, a, C.slow - 0.1);
          var chips = CF.pile(svg, 230, 5);
          CF.stack(tl, chips, C.whatever - 0.1, Math.max(0.14, (C.piles + 0.3 - C.whatever) / 5));
          CF.goSlow(tl, c, C.piles + 0.2);
          var climb = G.pill(svg, 540, 1440, "← THE FAILURE CLIMBS", { align: "mid", size: 28 });
          CF.pop(tl, climb, C.climbs - 0.1);
''')
FR["05-timeout"] = dict(note="Fix one, a timeout: if B doesn't answer fast, A gives up and moves on.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var a = CF.svc(top, 330, "A"), b = CF.svc(top, 750, "B");
          var l = CF.link(lines, a, b);
          CF.slowNow(b);
          // a stopwatch over the link
          var sw = el("g", {}, svg), cx = 540, cy = 1104;
          el("circle", { cx: cx, cy: cy, r: 40, class: "watch" }, sw);
          el("rect", { x: cx - 10, y: cy - 58, width: 20, height: 12, rx: 3, class: "watch-b" }, sw);
          var arc = el("circle", { cx: cx, cy: cy, r: 30, class: "watch-arc", transform: "rotate(-90 " + cx + " " + cy + ")" }, sw);
          var hand = el("path", { d: "M" + cx + " " + cy + "V" + (cy - 26), class: "watch-h" }, sw);
          el("text", { x: cx + 62, y: cy + 10, class: "lab-fg" }, sw).textContent = "TIMEOUT";
          var circ = 2 * Math.PI * 30;
          arc.setAttribute("stroke-dasharray", circ.toFixed(1) + " " + circ.toFixed(1));
          arc.setAttribute("stroke-dashoffset", circ.toFixed(1));
          tl.fromTo(sw, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, C.timeout - 0.2);
          // a request goes out; the stopwatch runs out before B answers; A gives up
          var t0 = C.answer - 0.6, run = Math.max(0.9, C.gives - 0.1 - t0);
          CF.travel(tl, req, [l.x0, CF.Y], [[[l.x1, CF.Y], 0.5], [[l.x1, CF.Y], run - 0.5], [[l.x0, CF.Y], 0.35]], t0);
          tl.fromTo(arc, { attr: { "stroke-dashoffset": circ } }, { attr: { "stroke-dashoffset": 0 }, duration: run, ease: "none", immediateRender: false }, t0);
          tl.fromTo(hand, { rotation: 0, svgOrigin: cx + " " + cy }, { rotation: 360, svgOrigin: cx + " " + cy, duration: run, ease: "none", immediateRender: false }, t0);
          var give = G.pill(svg, 540, 1440, "GIVE UP, MOVE ON", { align: "mid", size: 28 });
          CF.pop(tl, give, C.gives - 0.05);
''')
FR["06-breaker"] = dict(note="Fix two, a circuit breaker: after enough failures, stop calling B for a while and fail fast.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var a = CF.svc(top, 330, "A"), b = CF.svc(top, 750, "B");
          CF.slowNow(b);
          // the link, broken by a switch in the middle
          var x0 = 330 + CF.W / 2 + 10, x1 = 750 - CF.W / 2 - 12, s0 = 506, s1 = 574, Y = CF.Y;
          el("path", { d: "M" + x0 + " " + Y + "H" + s0 + "M" + s1 + " " + Y + "H" + x1, class: "ln" }, lines);
          G.arrowHead(lines, x1, Y, 0, "ln");
          var sw = el("g", {}, svg);
          el("circle", { cx: s0, cy: Y, r: 7, class: "sw-dot" }, sw);
          el("circle", { cx: s1, cy: Y, r: 7, class: "sw-dot" }, sw);
          var lever = el("path", { d: "M" + s0 + " " + Y + "L" + s1 + " " + Y, class: "sw-lev" }, sw);
          var name = el("text", { x: 540, y: Y + 120, class: "lab-fg mid" }, sw);
          name.textContent = "CIRCUIT BREAKER";
          tl.fromTo(sw, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, C.circuit - 0.2);
          // failures: two calls reach slow B and fail
          [0, 1].forEach(function (k) {
            var t = C.failures - 0.5 + k * 0.42;
            CF.travel(tl, req, [x0, Y], [[[x1, Y], 0.35]], t);
          });
          var no = CF.cross(svg, 750, 1170);
          CF.popX(tl, no, C.failures + 0.15);
          // stop: the breaker opens
          tl.fromTo(lever, { rotation: 0, svgOrigin: s0 + " " + Y }, { rotation: -38, svgOrigin: s0 + " " + Y, duration: 0.35, ease: "back.out(2)", immediateRender: false }, C.stop - 0.05);
          // fail fast: the next call bounces straight back at the open breaker
          CF.travel(tl, req, [x0, Y], [[[s0 - 14, Y], 0.22], [[x0, Y], 0.22]], C.fail - 0.35);
          var fast = G.pill(svg, 540, 1440, "OPEN · FAIL FAST", { align: "mid", size: 28 });
          CF.pop(tl, fast, C.fast - 0.1);
''')

CSS = '''
.svc-dead { fill: #0b0b0b; stroke: #8c8c8a; stroke-width: 2.6; stroke-dasharray: 10 9; }
.svc-t { font: 600 46px "Geist Mono", monospace; fill: #f2f2f0; text-anchor: middle; letter-spacing: 0.04em; }
.chip { fill: #c9c9c7; }
.trk { fill: #2a2a28; }
.trk-f { fill: #f2f2f0; }
.ex { font-size: 22px; }
.watch { fill: #0b0b0b; stroke: #f2f2f0; stroke-width: 3; }
.watch-b { fill: #f2f2f0; }
.watch-arc { fill: none; stroke: #8c8c8a; stroke-width: 6; }
.watch-h { stroke: #f2f2f0; stroke-width: 3.4; stroke-linecap: round; fill: none; }
.sw-dot { fill: #f2f2f0; }
.sw-lev { stroke: #f2f2f0; stroke-width: 5; stroke-linecap: round; fill: none; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"five": "five", "slower": "slower", "whole": "whole", "fail": "fail"}, {}),
    ("f02-slow", "02-slow.html", {"calls": "calls", "starts": "starts", "five": "five", "fifty": "fifty",
                                  "milliseconds": "milliseconds"}, {}),
    ("f03-pile", "03-pile.html", {"pile": "pile", "waiting": "waiting", "until": "until", "threads": "threads",
                                  "connections": "connections"}, {}),
    ("f04-spread", "04-spread.html", {"slow": "slow", "whatever": "whatever", "piles": "piles", "failure": "failure",
                                      "climbs": "climbs"}, {}),
    ("f05-timeout", "05-timeout.html", {"timeout": "timeout", "answer": "answer", "gives": "gives", "moves": "moves"}, {}),
    ("f06-breaker", "06-breaker.html", {"circuit": "circuit", "breaker": "breaker", "failures": "failures",
                                        "stop": "stop", "fail": "fail", "fast": "fast"}, {}),
    ("f07-recap", "07-recap.html", {"slow": "slow", "pile": "pile", "spread": "spread", "breakers": "breakers"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow", "twenty": "twenty"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"slower", "whole", "system", "fail"},
    {"five", "seconds", "fifty", "milliseconds"},
    {"pile", "waiting", "threads", "connections"},
    {"slow", "piles", "failure", "climbs"},
    {"timeout", "gives"},
    {"circuit", "breaker", "stop", "fail", "fast"},
    {"slow", "pile", "spread", "timeouts", "breakers"},
    {"save", "follow", "part", "twenty"},
]

EPISODE = "19"
STAGES = ["SLOW", "PILE UP", "SPREAD", "TIMEOUT", "BREAKER"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
# Step tag per frame (the recap and close share one).
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(STAGES)] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("slow", 0), ("pile", 1), ("spread", 2)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["SLOW", "PILE UP", "SPREAD"], ["slow", "pile", "spread"], "TIMEOUTS + BREAKERS", "breakers")
write_close(EP, 20, "twenty")
configure_build(EP, CONFIG)
add_css(EP, CSS)

# "TIMEOUT" and "BREAKER" sit side by side on the strip: a touch smaller and tighter so they don't touch.
chrome = EPS / EP / "src" / "chrome.tpl"
c = chrome.read_text(encoding="utf-8")
c = c.replace('.lbl { font: 500 28px "Geist Mono", monospace; letter-spacing: 0.06em;',
              '.lbl { font: 500 26px "Geist Mono", monospace; letter-spacing: 0.02em;')
chrome.write_text(c, encoding="utf-8")
print("ep19 templates written")
