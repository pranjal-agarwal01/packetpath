import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css

EP = "sd23-http-versions"

SCENE = r'''// Episode 23's picture: your BROWSER on the left, the SERVER on the right and the connection between them.
// A connection is a line (HTTP/1.1) or a pipe (HTTP/2, HTTP/3); a stream is a run of lettered packets (A, B, C).
// Packet motion is a pure function of the panel clock (one proxy tween per panel), so every frame seeks cleanly.
// build.py joins this file into one line: no comments after code, and every statement ends with a semicolon.
var HV = (function () {
  var el = G.el;
  var Y = 1300, BX = 200, SX = 880, X0 = 305, X1 = 795, LAB = 1441;
  var V = 230, XA = X0 + 24, XB = X1 - 24, D = (XB - XA) / V;

  function browser(parent) {
    var g = el("g", {}, parent), w = 190, h = 190;
    el("rect", { x: BX - w / 2, y: Y - h / 2, width: w, height: h, rx: 14, class: "card-fg" }, g);
    el("path", { d: "M" + (BX - w / 2) + " " + (Y - h / 2 + 36) + "H" + (BX + w / 2), class: "ln" }, g);
    [0, 1, 2].forEach(function (k) {
      el("circle", { cx: BX - w / 2 + 24 + k * 20, cy: Y - h / 2 + 18, r: 5, class: "dotf" }, g);
    });
    el("text", { x: BX, y: LAB, class: "lab-fg mid" }, g).textContent = "BROWSER";
    return g;
  }
  function server(parent) {
    var g = el("g", {}, parent), s = 110;
    G.wire(g, G.box(G.iso({ ox: SX, oy: Y + s * 0.45, k: 1 }), [-s / 2, 0, -s / 2], [s, s, s]), { fill: true });
    el("text", { x: SX, y: LAB, class: "lab-fg mid" }, g).textContent = "SERVER";
    return g;
  }
  // a phone, centred on (x, y)
  function phone(parent, x, y) {
    var g = el("g", {}, parent);
    el("rect", { x: x - 55, y: y - 95, width: 110, height: 190, rx: 18, class: "card-fg" }, g);
    el("path", { d: "M" + (x - 16) + " " + (y - 74) + "H" + (x + 16), class: "ln" }, g);
    el("path", { d: "M" + (x - 22) + " " + (y + 76) + "H" + (x + 22), class: "ln" }, g);
    el("text", { x: x, y: LAB, class: "lab-fg mid" }, g).textContent = "PHONE";
    return g;
  }
  // where a horizontal line at height y meets the server cube's left side
  function edge(y) { return y >= 1260 ? X1 : X1 + (1260 - y) * 1.43; }
  function line(parent, y, cls) {
    return el("path", { d: "M" + X0 + " " + y + "H" + edge(y), class: cls || "ln" }, parent);
  }
  // one connection drawn as a pipe of height h; lanes inside it are its streams
  function pipe(parent, h) {
    return el("rect", { x: X0, y: Y - h / 2, width: X1 - X0, height: h, rx: Math.min(h / 2, 26), class: "pipe" }, parent);
  }
  function lane(parent, y) {
    return el("path", { d: "M" + XA + " " + y + "H" + XB, class: "lane" }, parent);
  }
  // a name tag on a connection (outline) and the step's one message (filled)
  function tag(parent, y, text, x) {
    return G.pill(parent, x || (X0 + X1) / 2, y, text, { align: "mid", size: 26, h: 42, outline: true });
  }
  function say(parent, text, y, size) {
    return G.pill(parent, 540, y || 1062, text, { align: "mid", size: size || 30, h: size ? 52 : 54 });
  }
  // a stream packet: a white square with its stream's letter, centred on (0, 0); g.off is its waiting look
  // (hollow and dashed, letter still readable), cross-faded in while the packet is held
  function spkt(parent, letter) {
    var g = el("g", { opacity: 0 }, parent), on = el("g", {}, g), off = el("g", { opacity: 0 }, g);
    el("rect", { x: -18, y: -18, width: 36, height: 36, rx: 6, class: "sp" }, on);
    el("text", { x: 0, y: 8, class: "sp-t", "data-layout-allow-overlap": "" }, on).textContent = letter;
    el("rect", { x: -17, y: -17, width: 34, height: 34, rx: 6, class: "sp-w" }, off);
    el("text", { x: 0, y: 8, class: "sp-wt", "data-layout-allow-overlap": "" }, off).textContent = letter;
    g.on = on;
    g.off = off;
    return g;
  }
  // a plain request: the series' small solid cube
  function cube(parent) {
    var g = el("g", { opacity: 0 }, parent);
    G.solid(g, G.box(G.iso({ ox: 0, oy: 10, k: 1 }), [-10, 0, -10], [20, 20, 20]));
    return g;
  }
  function cross(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", {}, g);
    el("circle", { r: 18, class: "x-c" }, i);
    el("path", { d: "M-7 -7L7 7M7 -7L-7 7", class: "x-m" }, i);
    return i;
  }
  // 0 until a, up to 1 over 0.2s, held until b, back to 0 over 0.2s
  function ramp(t, a, b) {
    if (t <= a) return 0;
    if (t <= b) return Math.min(1, (t - a) / 0.2);
    return Math.max(0, Math.min(1, (b - a) / 0.2) - (t - b) / 0.2);
  }
  // the panel clock: paint(t) runs on every seek, from one proxy tween over the whole slot; it only sets
  // transforms and opacities from fixed coordinates (nothing is measured)
  function clock(tl, dur, paint) {
    var S = { t: 0 };
    paint(0);
    tl.fromTo(S, { t: 0 }, { t: dur, duration: dur, ease: "none", immediateRender: false, onUpdate: function () { paint(S.t); } }, 0);
  }
  // packets P = [{ n, e (enters at xs), y, pause: [t0, t1], wait, gone: [t0, t1] }] moving from xs to xe at V px/s;
  // `wait` packets turn hollow while held, `gone` is the lost one
  function place(P, t, xs, xe) {
    var L = Math.abs(xe - xs), dir = xe > xs ? 1 : -1;
    P.forEach(function (p) {
      var run = t - p.e;
      if (p.pause) run -= Math.max(0, Math.min(t, p.pause[1]) - p.pause[0]);
      var d = run * V;
      var a = t < p.e ? 0 : Math.max(0, Math.min(1, d / 16, (L - d) / 16));
      if (p.gone) a *= 1 - ramp(t, p.gone[0], p.gone[1]);
      if (p.n.off) {
        var w = p.pause && p.wait ? ramp(t, p.pause[0] + 0.05, p.pause[1]) : 0;
        p.n.on.setAttribute("opacity", (1 - w).toFixed(3));
        p.n.off.setAttribute("opacity", w.toFixed(3));
      }
      p.n.setAttribute("transform", "translate(" + (xs + dir * d).toFixed(1) + " " + p.y + ")");
      p.n.setAttribute("opacity", a.toFixed(3));
    });
  }
  function flow(tl, dur, P, xs, xe) {
    clock(tl, dur, function (t) { place(P, t, xs == null ? XA : xs, xe == null ? XB : xe); });
  }
  // round trips on the HTTP/1.1 lines: list = [[y, start], ...], d = one way, in seconds
  function trips(tl, parent, dur, list, d) {
    var P = list.map(function (q) { return { n: cube(parent), y: q[0], e: q[1] }; });
    clock(tl, dur, function (t) {
      P.forEach(function (p) {
        var u = (t - p.e) / d, xs = X0 + 16, xe = edge(p.y) - 16, f;
        if (u <= 0 || u >= 2) { p.n.setAttribute("opacity", 0); return; }
        f = u <= 1 ? u : 2 - u;
        f = f * f * (3 - 2 * f);
        p.n.setAttribute("transform", "translate(" + (xs + (xe - xs) * f).toFixed(1) + " " + p.y + ")");
        p.n.setAttribute("opacity", Math.min(1, u * 8, (2 - u) * 8).toFixed(3));
      });
    });
  }
  // the hook's rows: a version pill and three stream bars; the bars not in `flowing` are stalled at the lost packet
  function row(parent, y, label, flowing) {
    var g = el("g", {}, parent), XS = 610, A = 380, B = 930;
    g.lab = G.pill(g, 120, y, label, { size: 30, h: 54 });
    ["A", "B", "C"].forEach(function (s, k) {
      var by = y + (k - 1) * 50, on = flowing.indexOf(s) >= 0;
      el("text", { x: 336, y: by + 9, class: "bar-l" }, g).textContent = s;
      el("path", { d: "M" + A + " " + by + "H" + B, class: "bar-t" }, g);
      el("path", { d: "M" + A + " " + by + "H" + (on ? B : XS), class: on ? "bar-f" : "bar-s" }, g);
    });
    g.x = cross(g, XS + 34, y);
    return g;
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, t);
  }
  function popX(tl, node, t) {
    tl.fromTo(node, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, t);
  }
  function pulse(tl, node, t, s) {
    s = s || 1.1;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  return { Y: Y, X0: X0, X1: X1, XA: XA, XB: XB, V: V, D: D, browser: browser, server: server, phone: phone,
    edge: edge, line: line, pipe: pipe, lane: lane, tag: tag, say: say, spkt: spkt, cube: cube, cross: cross,
    clock: clock, place: place, flow: flow, trips: trips, row: row, pop: pop, popX: popX, pulse: pulse };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): one lost packet. On HTTP/2 every stream stalls; on HTTP/3 only its own.", body='''
          var top = el("g", {}, svg);
          HV.say(svg, "ONE LOST PACKET");
          var h2 = HV.row(top, 1205, "HTTP/2", []);
          var h3 = HV.row(top, 1410, "HTTP/3", ["A", "C"]);
          HV.pulse(tl, h2.x, Math.max(0.05, C.lost - 0.05), 1.35);
          HV.pulse(tl, h2.lab, Math.max(0.05, C.stall - 0.05), 1.12);
          HV.pulse(tl, h3, C.not - 0.05, 1.04);
''')
FR["02-http1"] = dict(note="HTTP/1.1: one request at a time per connection, so browsers open several connections at once.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          HV.browser(top);
          HV.server(top);
          var L = [HV.Y - 56, HV.Y, HV.Y + 56];
          HV.line(lines, L[1]);
          var more = el("g", { opacity: 0 }, lines);
          HV.line(more, L[0]);
          HV.line(more, L[2]);
          HV.tag(svg, 1196, "HTTP/1.1");
          HV.pop(tl, HV.say(svg, "ONE REQUEST AT A TIME"), Math.max(0.05, C.one - 0.1));
          tl.fromTo(more, { opacity: 0 }, { opacity: 1, duration: 0.4, ease: "power2.out", immediateRender: false }, C.several - 0.15);
          var d = 0.62, t1 = Math.max(0.05, C.one - 0.15), t2 = t1 + 2 * d + 0.2, t3 = C.connections - 0.15;
          HV.trips(tl, req, C.dur, [[L[1], t1], [L[1], t2], [L[0], t3], [L[1], t3], [L[2], t3]], d);
''')
FR["03-http2"] = dict(note="HTTP/2: every request over one connection, as separate streams (A, B, C) that take turns.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), pk = el("g", {}, svg);
          HV.browser(top);
          HV.server(top);
          HV.pipe(lines, 64);
          var t0 = Math.max(0.05, C.sends - 0.1), P = [];
          for (var k = 0; k < 18; k++) P.push({ n: HV.spkt(pk, "ABC"[k % 3]), e: t0 + k * 0.32, y: HV.Y });
          HV.flow(tl, C.dur, P);
          HV.pop(tl, HV.tag(svg, 1222, "HTTP/2 · ONE CONNECTION"), C.one - 0.1);
          HV.pop(tl, HV.say(svg, "STREAMS TAKE TURNS"), C.streams - 0.1);
''')
FR["04-stall"] = dict(note="That connection is TCP: one packet (B) goes missing and every stream behind it waits for the resend.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), pk = el("g", {}, svg), fx = el("g", {}, svg);
          HV.browser(top);
          HV.server(top);
          HV.pipe(lines, 64);
          HV.pop(tl, HV.tag(svg, 1222, "TCP"), Math.max(0.05, C.tcp - 0.1));
          // the pipe is already flowing at the start; the packet at x = 590 when "missing" is said is lost (a B),
          // and the C, A and B behind it stop and turn hollow: TCP hands nothing on until the gap is filled
          var ts = C.missing - 0.05, xl = 590, gap = 0.32, eL = ts - (xl - HV.XA) / HV.V, P = [];
          for (var k = Math.ceil((-HV.D - eL) / gap); k <= 3; k++) {
            var p = { n: HV.spkt(pk, "ABC"[((k + 1) % 3 + 3) % 3]), e: eL + k * gap, y: HV.Y };
            if (k === 0) { p.pause = [ts, Infinity]; p.gone = [ts, Infinity]; }
            if (k > 0) { p.pause = [ts, Infinity]; p.wait = true; }
            P.push(p);
          }
          HV.flow(tl, C.dur, P);
          HV.popX(tl, HV.cross(fx, xl, HV.Y), ts + 0.05);
          HV.pop(tl, HV.say(svg, "EVERY STREAM WAITS"), C.waits - 0.1);
''')
FR["05-http3"] = dict(note="HTTP/3 runs on QUIC over UDP: three lanes in one connection; B loses a packet and only B waits.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), pk = el("g", {}, svg), fx = el("g", {}, svg);
          HV.browser(top);
          HV.server(top);
          HV.pipe(lines, 172);
          var LY = [HV.Y - 54, HV.Y, HV.Y + 54];
          LY.forEach(function (y) { HV.lane(lines, y); });
          var q = HV.tag(svg, 1172, "QUIC · UDP");
          HV.pop(tl, q, Math.max(0.05, C.quic - 0.1));
          HV.pulse(tl, q, C.udp - 0.05, 1.1);
          // each lane is its own stream; lane B loses the packet at x = 610 on "each" and holds until "loss",
          // while A and C keep flowing; then the gap is filled and B carries on (x = 610 keeps the two held
          // B packets clear of the entry fade)
          var t1 = C.each - 0.05, t2 = C.loss + 0.1, xl = 610, gap = 0.55, P = [];
          [0, 1, 2].forEach(function (j) {
            var eL = t1 - (xl - HV.XA) / HV.V + (j - 1) * gap / 3;
            for (var k = Math.ceil((-HV.D - eL) / gap); eL + k * gap < C.dur; k++) {
              var p = { n: HV.spkt(pk, "ABC"[j]), e: eL + k * gap, y: LY[j] };
              if (j === 1 && k === 0) { p.pause = [t1, t2]; p.gone = [t1, t2]; }
              else if (j === 1 && k > 0 && p.e < t1) { p.pause = [t1, t2]; p.wait = true; }
              else if (j === 1 && k > 0) { p.e += t2 - t1; }
              P.push(p);
            }
          });
          HV.flow(tl, C.dur, P);
          var x = HV.cross(fx, xl, LY[1]);
          HV.popX(tl, x, t1 + 0.05);
          tl.fromTo(x, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, t2);
          HV.pop(tl, HV.say(svg, "EACH STREAM ON ITS OWN"), C.stream - 0.1);
''')
FR["06-switch"] = dict(note="QUIC also connects faster, and the connection survives the phone moving from Wi-Fi to mobile data.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), pk = el("g", {}, svg);
          var PX = 210, xs = HV.X1 - 16, xe = PX + 86;
          HV.phone(top, PX, HV.Y);
          HV.server(top);
          el("path", { d: "M" + (PX + 70) + " " + HV.Y + "H" + HV.X1, class: "ln-fg" }, lines);
          // data keeps coming down the same connection the whole time, through the switch
          var gap = 0.5, P = [];
          for (var k = Math.ceil(-((xs - xe) / HV.V) / gap); k * gap < C.dur; k++) P.push({ n: HV.cube(pk), e: k * gap, y: HV.Y });
          HV.flow(tl, C.dur, P, xs, xe);
          var wifi = G.pill(svg, PX, 1166, "WI-FI", { align: "mid", size: 24, h: 40 });
          var mob = G.pill(svg, PX, 1166, "MOBILE", { align: "mid", size: 24, h: 40 });
          [wifi, mob].forEach(function (g) { g.querySelector("text").setAttribute("data-layout-allow-overlap", ""); });
          mob.setAttribute("opacity", 0);
          HV.pulse(tl, wifi, C.wifi - 0.05, 1.12);
          tl.fromTo(wifi, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, C.mobile - 0.1);
          tl.fromTo(mob, { opacity: 0 }, { opacity: 1, duration: 0.2, immediateRender: false }, C.mobile - 0.1);
          HV.pop(tl, HV.say(svg, "FEWER ROUND TRIPS TO CONNECT", 1062, 28), Math.max(0.05, C.faster - 0.1));
          HV.pop(tl, HV.tag(svg, 1374, "SAME CONNECTION", 540), C.survive - 0.1);
''')

CSS = '''
.sp { fill: #f2f2f0; }
.sp-t { font: 600 22px "Geist Mono", monospace; fill: #050505; text-anchor: middle; }
.sp-w { fill: #050505; stroke: #8c8c8a; stroke-width: 2.4; stroke-dasharray: 5 5; }
.sp-wt { font: 600 22px "Geist Mono", monospace; fill: #8c8c8a; text-anchor: middle; }
.pipe { fill: none; stroke: #8c8c8a; stroke-width: 2.4; }
.lane { stroke: #2e2e2c; stroke-width: 2; stroke-dasharray: 6 8; fill: none; }
.bar-s { stroke: #5e5e5c; stroke-width: 18; stroke-linecap: round; fill: none; }
.bar-l { font: 600 26px "Geist Mono", monospace; fill: #8c8c8a; text-anchor: middle; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"lost": "lost", "stall": "stall", "whole": "whole", "n2": "2", "not": "not",
                                  "n3": "3"}, {}),
    ("f02-http1", "02-http1.html", {"http": "http", "v11": "1.1", "one": "one", "time": "time",
                                    "connection": "connection", "browsers": "browsers", "several": "several",
                                    "connections": "connections", "once": "once"}, {}),
    ("f03-http2", "03-http2.html", {"sends": "sends", "every": "every", "one": "one", "connection": "connection",
                                    "separate": "separate", "streams": "streams", "take": "take", "turns": "turns"}, {}),
    ("f04-stall", "04-stall.html", {"connection": "connection", "tcp": "tcp", "packet": "packet",
                                    "missing": "missing", "every": "every", "stream": "stream", "waits": "waits",
                                    "resend": "resend"}, {}),
    ("f05-http3", "05-http3.html", {"runs": "runs", "quic": "quic", "udp": "udp", "each": "each", "stream": "stream",
                                    "recovers": "recovers", "loss": "loss", "own": "own"}, {}),
    ("f06-switch", "06-switch.html", {"connects": "connects", "faster": "faster", "survive": "survive",
                                      "phone": "phone", "switching": "switching", "wifi": "wi-fi",
                                      "mobile": "mobile", "data": "data"}, {}),
    ("f07-recap", "07-recap.html", {"several": "several", "one": "one", "independent": "independent",
                                    "lost": "lost", "stalls": "stalls"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n24": "twenty-four"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"lost", "packet", "stall", "whole", "page", "not"},
    {"1.1", "one", "request", "time", "several", "connections"},
    {"2", "one", "connection", "separate", "streams", "turns"},
    {"tcp", "packet", "missing", "every", "stream", "waits", "resend"},
    {"3", "quic", "udp", "each", "stream", "own"},
    {"faster", "survive", "switching", "wi-fi", "mobile"},
    {"several", "one", "independent", "streams", "lost", "stalls"},
    {"save", "follow", "part", "twenty-four"},
]

EPISODE = "23"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["HTTP/1", "HTTP/2", "STALL", "HTTP/3", "SWITCH"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from the cover on
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in
                           enumerate(["HTTP/1.1", "HTTP/2", "HEAD-OF-LINE BLOCKING", "HTTP/3 ON QUIC",
                                      "FASTER, AND IT MOVES"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("several", 0), ("one", 1), ("independent", 3)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["HTTP/1.1 · SEVERAL", "HTTP/2 · ONE", "HTTP/3 · INDEPENDENT"], ["several", "one", "independent"],
            "A LOST PACKET STALLS ONE", "stalls")
write_close(EP, 24, "twenty-four")
configure_build(EP, CONFIG)
add_css(EP, CSS)
print("ep23 templates written")
