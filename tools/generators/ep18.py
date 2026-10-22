import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css

EP = "sd18-netflix"

SCENE = r'''// Episode 18's picture (simplified, from Netflix's public Open Connect material): your TV, Netflix's
// control servers drawn as a cloud (they run on AWS), and Open Connect boxes inside your internet provider.
var NF = (function () {
  var el = G.el;

  function seg(parent, a, b, cls) {
    return el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: cls || "ln" }, parent);
  }
  function tv(parent, x, y, label) {
    var g = el("g", {}, parent);
    el("rect", { x: x - 110, y: y - 70, width: 220, height: 140, rx: 12, class: "card-fg" }, g);
    el("path", { d: "M" + x + " " + (y + 70) + "V" + (y + 88) + "M" + (x - 44) + " " + (y + 90) + "H" + (x + 44), class: "ln-fg" }, g);
    var p = el("path", { d: "M" + (x - 16) + " " + (y - 24) + "L" + (x + 24) + " " + y + "L" + (x - 16) + " " + (y + 24) + "Z", class: "play" }, g);
    if (label) el("text", { x: x, y: y + 128, class: "lab-fg mid" }, g).textContent = label;
    g.play = p;
    return g;
  }
  // a cloud outline: flat base, three bumps (all arcs drawn counter-clockwise on screen)
  function cloud(parent, cx, cy, cls, label) {
    var g = el("g", {}, parent);
    var d = "M" + (cx - 95) + " " + (cy + 35) + "H" + (cx + 95) +
      "A40 40 0 0 0 " + (cx + 62) + " " + (cy - 18) +
      "A54 54 0 0 0 " + (cx - 30) + " " + (cy - 36) +
      "A46 46 0 0 0 " + (cx - 95) + " " + (cy + 35) + "Z";
    el("path", { d: d, class: cls || "cloud" }, g);
    if (label) el("text", { x: cx, y: cy + 78, class: "lab mid" }, g).textContent = label;
    return g;
  }
  // an Open Connect box: a wireframe cube, with a bright copy for "this one"
  function box(parent, x, y, s, label) {
    var g = el("g", {}, parent), B = G.box(G.iso({ ox: x, oy: y, k: 1 }), [-s / 2, 0, -s / 2], [s, s, s]);
    G.wire(el("g", {}, g), B, { fill: true });
    var hi = el("g", { class: "hi", opacity: 0 }, g);
    G.wire(hi, B, { fill: true });
    if (label) el("text", { x: x, y: y + s * 0.55 + 34, class: "lab-fg mid" }, g).textContent = label;
    g.hi = hi;
    return g;
  }
  function building(parent, x0, y0, x1, y1, label) {
    var g = el("g", {}, parent);
    el("rect", { x: x0, y: y0, width: x1 - x0, height: y1 - y0, rx: 14, class: "card" }, g);
    el("text", { x: (x0 + x1) / 2, y: y0 + 50, class: "lab mid" }, g).textContent = label;
    return g;
  }
  function film(parent) {
    var g = el("g", { opacity: 0 }, parent);
    el("rect", { x: -23, y: -17, width: 46, height: 34, rx: 4, class: "film" }, g);
    el("path", { d: "M-17 -11H17M-17 11H17", class: "film-h" }, g);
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
  // a steady stream of K packets from a to b, moving from t0 to the end of the panel
  function stream(tl, parent, a, b, K, t0, dur, rate, visibleAtStart) {
    var g = el("g", visibleAtStart ? {} : { opacity: 0 }, parent), ps = [];
    for (var i = 0; i < K; i++) { var p = packet(g); p.setAttribute("opacity", 1); ps.push(p); }
    var S = { p: 0 };
    function draw() {
      for (var i = 0; i < K; i++) {
        var f = ((i / K) + S.p) % 1, x = a[0] + f * (b[0] - a[0]), y = a[1] + f * (b[1] - a[1]);
        ps[i].setAttribute("transform", "translate(" + x.toFixed(1) + " " + (y - 10).toFixed(1) + ")");
        ps[i].setAttribute("opacity", Math.min(1, f * 8, (1 - f) * 8).toFixed(2));
      }
    }
    draw();
    if (!visibleAtStart) tl.fromTo(g, { opacity: 0 }, { opacity: 1, duration: 0.3 }, t0);
    tl.fromTo(S, { p: 0 }, { p: dur * rate, duration: dur, ease: "none", onUpdate: draw, immediateRender: false }, t0);
    return g;
  }
  function cross(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", {}, g);
    el("circle", { r: 18, class: "x-c" }, i);
    el("path", { d: "M-7 -7L7 7M7 -7L-7 7", class: "x-m" }, i);
    return i;
  }
  function punch(tl, node, t, s) {
    s = s || 1.1;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, t);
  }
  return { seg: seg, tv: tv, cloud: cloud, box: box, building: building, film: film, packet: packet, travel: travel,
    stream: stream, cross: cross, punch: punch, pop: pop };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): the show isn't coming from the cloud; it streams from a box near your TV.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          NF.seg(lines, [688, 1150], [372, 1286], "dash");
          NF.seg(lines, [600, 1352], [372, 1340], "ln-fg");
          var cl = NF.cloud(top, 790, 1105, "cloud-dim", "CLOUD");
          NF.tv(top, 250, 1330);
          NF.box(top, 662, 1395, 70, "NEAR YOU");
          NF.cross(svg, 530, 1218);
          // the stream from the nearby box is already flowing at frame 1 (frame 1 is the cover)
          NF.stream(tl, req, [600, 1352], [380, 1341], 5, 0, C.dur, 0.45, true);
          var not = G.pill(svg, 330, 1060, "NOT FROM THE CLOUD", { align: "mid", size: 28 });
          NF.punch(tl, not, C.cloud - 0.05, 1.08);
          var simp = G.pill(svg, 870, 1470, "SIMPLIFIED", { align: "mid", size: 22, h: 38, outline: true });
''')
FR["02-boxes"] = dict(note="Netflix runs its own delivery network, Open Connect, with servers inside internet providers.", body='''
          var top = el("g", {}, svg);
          NF.building(top, 170, 1040, 910, 1410, "YOUR INTERNET PROVIDER");
          var oc = G.pill(svg, 540, 1462, "NETFLIX OPEN CONNECT", { align: "mid", size: 28 });
          NF.pop(tl, oc, C.open - 0.05);
          var b1 = NF.box(top, 410, 1300, 84, "BOX"), b2 = NF.box(top, 670, 1300, 84, "BOX");
          [b1, b2].forEach(function (b, k) {
            tl.fromTo(b, { opacity: 0, y: -20 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, C.servers - 0.15 + k * 0.18);
          });
''')
FR["03-fill"] = dict(note="In quiet, off-peak hours, those boxes fill up with shows people are likely to watch.", body='''
          var top = el("g", {}, svg), chips = el("g", {}, svg);
          NF.building(top, 170, 1040, 910, 1410, "YOUR INTERNET PROVIDER");
          var b1 = NF.box(top, 410, 1300, 84, "BOX"), b2 = NF.box(top, 670, 1300, 84, "BOX");
          var off = G.pill(svg, 540, 1462, "OFF-PEAK HOURS", { align: "mid", size: 28, outline: true });
          NF.pop(tl, off, C.offpeak - 0.05);
          // shows (film frames) drop in and sit on top of the boxes
          var spots = [[385, 1188], [437, 1188], [645, 1188], [697, 1188]];
          spots.forEach(function (s, k) {
            var f = NF.film(chips);
            var t = C.fill - 0.1 + k * Math.max(0.16, (C.watch - C.fill) / 5);
            tl.fromTo(f, { x: s[0], y: s[1] - 110, opacity: 0 }, { x: s[0], y: s[1], opacity: 1, duration: 0.45, ease: "power2.out" }, t);
          });
          tl.fromTo([b1.hi, b2.hi], { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.watch - 0.1);
''')
FR["04-play"] = dict(note="You press play; the app first asks Netflix's control servers, which do run on Amazon's cloud.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          NF.seg(lines, [372, 1316], [668, 1160], "ln");
          var t = NF.tv(top, 250, 1370, "YOUR TV");
          NF.punch(tl, t.play, C.play - 0.05, 1.3);
          var cl = NF.cloud(top, 760, 1120, "cloud");
          var aws = el("text", { x: 760, y: 1200, class: "lab-fg mid" }, svg);
          aws.textContent = "CONTROL · AWS";
          NF.pop(tl, aws, C.control - 0.1);
          NF.travel(tl, req, [372, 1316], [[[668, 1160], 0.7]], C.asks - 0.15);
          NF.punch(tl, cl, C.cloud - 0.05, 1.06);
''')
FR["05-steer"] = dict(note="The control servers pick the best nearby box with your show and send back where to stream from.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          NF.seg(lines, [292, 1188], [248, 1312], "ln-dim");
          NF.cloud(top, 300, 1090, "cloud", "CONTROL · AWS");
          NF.tv(top, 230, 1400);
          var far = NF.box(top, 860, 1420, 64, "BOX 1"), near = NF.box(top, 620, 1420, 64, "BOX 2");
          far.setAttribute("opacity", 0.45);
          tl.fromTo(near.hi, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.nearby - 0.1);
          var ring = el("circle", { cx: 620, cy: 1384, r: 64, class: "ring" }, svg);
          tl.fromTo(ring, { opacity: 0, scale: 0.7, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }, C.box - 0.1);
          NF.travel(tl, req, [292, 1188], [[[248, 1312], 0.5]], C.send - 0.1);
          var where = G.pill(svg, 600, 1236, "STREAM FROM: BOX 2", { align: "mid", size: 26 });
          NF.pop(tl, where, C.stream - 0.1);
''')
FR["06-stream"] = dict(note="The video streams from that box, and quality shifts up or down with your connection.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          NF.seg(lines, [586, 1362], [372, 1352], "ln-fg");
          NF.tv(top, 250, 1350, "YOUR TV");
          NF.box(top, 660, 1400, 76, "BOX 2");
          NF.stream(tl, req, [586, 1362], [380, 1352], 5, C.streams - 0.2, C.dur - C.streams + 0.2, 0.55, false);
          var hd = G.pill(svg, 470, 1200, "QUALITY: HD", { align: "mid", size: 28 });
          var sd = G.pill(svg, 470, 1200, "QUALITY: SD", { align: "mid", size: 28, outline: true });
          sd.setAttribute("opacity", 0);
          // HD and SD swap in place: intentional overlap
          [hd, sd].forEach(function (g) { g.querySelector("text").setAttribute("data-layout-allow-overlap", ""); });
          NF.pop(tl, hd, C.quality - 0.1);
          tl.fromTo(hd, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, C.down - 0.05);
          tl.fromTo(sd, { opacity: 0 }, { opacity: 1, duration: 0.2, immediateRender: false }, C.down - 0.05);
          tl.fromTo(sd, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, C.connection + 0.1);
          tl.fromTo(hd, { opacity: 0 }, { opacity: 1, duration: 0.2, immediateRender: false }, C.connection + 0.1);
          var ad = el("text", { x: 470, y: 1140, class: "lab mid" }, svg);
          ad.textContent = "FOLLOWS YOUR CONNECTION";
          NF.pop(tl, ad, C.up - 0.1);
''')

CSS = '''
.play { fill: #f2f2f0; }
.cloud { fill: #0b0b0b; stroke: #f2f2f0; stroke-width: 3; stroke-linejoin: round; }
.cloud-dim { fill: #0b0b0b; stroke: #5e5e5c; stroke-width: 2.6; stroke-linejoin: round; }
.film { fill: #f2f2f0; }
.film-h { stroke: #050505; stroke-width: 3; stroke-dasharray: 4 5; fill: none; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"netflix": "netflix", "cloud": "cloud", "box": "box", "near": "near"}, {}),
    ("f02-boxes", "02-boxes.html", {"netflix": "netflix", "open": "open", "connect": "connect", "servers": "servers",
                                    "providers": "providers"}, {}),
    ("f03-fill", "03-fill.html", {"quiet": "quiet", "offpeak": "off-peak", "servers": "servers", "fill": "fill",
                                  "shows": "shows", "watch": "watch"}, {}),
    ("f04-play", "04-play.html", {"press": "press", "play": "play", "app": "app", "asks": "asks", "control": "control",
                                  "cloud": "cloud"}, {}),
    ("f05-steer", "05-steer.html", {"pick": "pick", "nearby": "nearby", "box": "box", "send": "send",
                                    "stream": "stream"}, {}),
    ("f06-stream", "06-stream.html", {"streams": "streams", "box": "box", "quality": "quality", "up": "up",
                                      "down": "down", "connection": "connection"}, {}),
    ("f07-recap", "07-recap.html", {"fill": "fill", "ask": "ask", "stream": "stream", "close": "close"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "nineteen": "nineteen"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"netflix", "cloud", "box", "near"},
    {"open", "connect", "servers", "inside"},
    {"off-peak", "fill", "shows", "likely"},
    {"play", "asks", "control", "amazon's", "cloud"},
    {"pick", "nearby", "box", "stream"},
    {"streams", "box", "quality", "shifts"},
    {"fill", "off-peak", "ask", "cloud", "stream", "nearby", "close"},
    {"save", "follow", "part", "nineteen"},
]

EPISODE = "18"
STAGES = ["BOXES", "FILL", "PLAY", "STEER", "STREAM"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
# Step tag per frame (the recap and close share one).
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(STAGES)] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("fill", 1), ("ask", 2), ("stream", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["FILL OFF-PEAK", "ASK THE CLOUD", "STREAM NEARBY"], ["fill", "ask", "stream"],
            "IT WAS ALREADY CLOSE BY", "close")
write_close(EP, 19, "nineteen")
configure_build(EP, CONFIG)
add_css(EP, CSS)
print("ep18 templates written")
