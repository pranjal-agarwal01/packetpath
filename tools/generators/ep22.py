import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css

EP = "sd22-ip-ports"

SCENE = r'''// Episode 22's picture: your LAPTOP with three apps (BROWSER, SPOTIFY, WHATSAPP) on one IP address, a
// BUILDING for the analogy (the IP is the street address, the port the flat number), and a SERVER on port 443.
// Steps 3-5 share one layout: laptop on the left, server on the right, joined at the browser's row.
var PT = (function () {
  var el = G.el;
  var APPS = ["BROWSER", "SPOTIFY", "WHATSAPP"];
  // (build.py joins this file into one line: comments go on their own lines, never after code)
  // laptop screen (top-left corner, size); app tiles (inset, width, height, gap); the browser row, where the
  // connection leaves; the server cube (centre, size); the right end and width of the server's ":443" chip
  var LX = 110, LY = 1110, SW = 340, SH = 240;
  var TX = 20, TW = 300, TH = 62, TG = 8;
  var ROWY = LY + 19 + TH / 2;
  var SX = 850, SY = 1180, SS = 100;
  var SPX = 776, PW = 4 * 24 * 0.64 + 24;
  // the building: base centre on screen, footprint, height, floor lines (ground floor 0-70, then three floors)
  var BX = 580, BY = 1370, BW = 210, BD = 120, BH = 250, FL = [70, 130, 190, 250];
  var BP = G.iso({ ox: BX, oy: BY, k: 1 });

  // a pill sized for Geist Mono (0.6em advance plus 0.04em tracking); cls: "nc" filled, "nc-o" outline, "nc-d" dim
  function chip(parent, x, y, text, o) {
    o = o || {};
    var size = o.size || 26, pad = o.pad == null ? 14 : o.pad, h = o.h || 42, cls = o.cls || "nc";
    var w = Math.max(o.minw || 0, text.length * size * 0.64 + 2 * pad);
    var x0 = o.align === "mid" ? x - w / 2 : o.align === "end" ? x - w : x;
    var g = el("g", {}, parent);
    el("rect", { x: x0.toFixed(1), y: y - h / 2, width: w.toFixed(1), height: h, rx: 7, class: cls }, g);
    var t = el("text", { x: (x0 + w / 2).toFixed(1), y: (y + size * 0.36).toFixed(1), class: cls + "-t mid", style: "font-size:" + size + "px" }, g);
    t.textContent = text;
    g.w = w; g.x0 = x0;
    return g;
  }
  // a number that starts dim (or outlined) and lights on cue: two chips in one place, crossfaded
  function num(parent, x, y, text, o) {
    o = o || {};
    var g = el("g", {}, parent);
    var d = chip(g, x, y, text, Object.assign({}, o, { cls: o.base || "nc-d" }));
    var l = chip(g, x, y, text, Object.assign({}, o, { cls: "nc" }));
    l.setAttribute("opacity", 0);
    [d, l].forEach(function (c) { c.querySelector("text").setAttribute("data-layout-allow-overlap", ""); });
    g.dim = d; g.lit = l; g.x0 = d.x0; g.w = d.w;
    return g;
  }
  // an app tile; g.lit is its lit (filled) state, hidden until it lights
  function tile(parent, x, y, name, dim) {
    var g = el("g", dim ? { opacity: 0.35 } : {}, parent);
    el("rect", { x: x, y: y, width: TW, height: TH, rx: 10, class: "tile" }, g);
    el("text", { x: x + 18, y: y + TH / 2 + 8.5, class: "tile-t" }, g).textContent = name;
    var lit = el("g", { opacity: 0 }, g);
    el("rect", { x: x, y: y, width: TW, height: TH, rx: 10, class: "tile-lit" }, lit);
    var lt = el("text", { x: x + 18, y: y + TH / 2 + 8.5, class: "tile-lt", "data-layout-allow-overlap": "" }, lit);
    lt.textContent = name;
    g.lit = lit;
    return g;
  }
  // the laptop: screen with the three app tiles stacked, and its base; o.dim marks dim tiles
  function laptop(parent, x, y, o) {
    o = o || {};
    var g = el("g", {}, parent);
    el("rect", { x: x, y: y, width: SW, height: SH, rx: 14, class: "card-fg" }, g);
    el("path", { d: "M" + (x - 24) + " " + (y + SH + 16) + "H" + (x + SW + 24) + "L" + (x + SW + 10) + " " + (y + SH) +
      "H" + (x - 10) + "Z", class: "card-fg" }, g);
    var tiles = APPS.map(function (name, k) {
      return tile(g, x + TX, y + 19 + k * (TH + TG), name, o.dim && o.dim[k]);
    });
    return { g: g, tiles: tiles };
  }
  // where tile k's port chip sits (its right end and row centre), in the steps 3-5 layout
  function portXY(k) { return [LX + TX + TW - 12, LY + 19 + k * (TH + TG) + TH / 2]; }
  function portChip(parent, k, text, cls) {
    var p = portXY(k);
    return chip(parent, p[0], p[1], text, { align: "end", size: 24, h: 38, pad: 12, cls: cls });
  }
  // the server: a wireframe cube on the right, labelled
  function server(parent) {
    var g = el("g", {}, parent);
    var B = G.box(G.iso({ ox: SX, oy: SY + SS * 0.45, k: 1 }), [-SS / 2, 0, -SS / 2], [SS, SS, SS]);
    G.wire(el("g", {}, g), B, { fill: true });
    el("text", { x: SX, y: SY + 120, class: "lab-fg mid" }, g).textContent = "SERVER";
    return g;
  }
  function srvPort(parent, cls) {
    return chip(parent, SPX, ROWY, ":443", { align: "end", size: 24, h: 38, pad: 12, cls: cls || "nc-o" });
  }
  // the connection: laptop screen edge to the server's port chip, at the browser's row
  function link(parent, cls) {
    return el("path", { d: "M" + (LX + SW) + " " + ROWY + "H" + (SPX - PW).toFixed(1), class: cls || "ln-fg" }, parent);
  }
  // the building: a tall wireframe block, three floors of windows over a ground-floor door
  function building(parent) {
    var g = el("g", {}, parent);
    G.wire(g, G.box(BP, [-BW / 2, 0, -BD / 2], [BW, BH, BD]), { fill: true });
    var d = "";
    function quad(pts) { d += G.poly(pts.map(BP)); }
    for (var f = 0; f < 3; f++) {
      var y0 = FL[f] + 16, y1 = FL[f + 1] - 16;
      [-62, 0, 62].forEach(function (x) {
        quad([[x - 17, y0, BD / 2], [x + 17, y0, BD / 2], [x + 17, y1, BD / 2], [x - 17, y1, BD / 2]]);
      });
      [-28, 28].forEach(function (z) {
        quad([[BW / 2, y0, z - 14], [BW / 2, y0, z + 14], [BW / 2, y1, z + 14], [BW / 2, y1, z - 14]]);
      });
    }
    el("path", { d: d, class: "win" }, g);
    var dd = [[-20, 0, BD / 2], [-20, 50, BD / 2], [20, 50, BD / 2], [20, 0, BD / 2]].map(BP);
    el("path", { d: "M" + dd.map(function (p) { return p[0].toFixed(1) + " " + p[1].toFixed(1); }).join("L"), class: "door" }, g);
    return g;
  }
  // the street address: a plate on the left, its leader ending at the door (dim: drawn grey, as context)
  function plate(parent, text, dim) {
    var g = el("g", {}, parent), p = BP([-20, 25, BD / 2]);
    chip(g, p[0] - 110, p[1], text, { align: "end", size: 28, h: 48, cls: dim ? "nc-d" : "nc" });
    el("path", { d: "M" + (p[0] - 108).toFixed(1) + " " + p[1].toFixed(1) + "H" + (p[0] - 8).toFixed(1), class: dim ? "ln-dim" : "ln-fg" }, g);
    el("circle", { cx: (p[0] - 4).toFixed(1), cy: p[1].toFixed(1), r: 5, class: dim ? "dotf" : "fg" }, g);
    return g;
  }
  // the flat numbers: one callout per floor, fanned out from the building's right edge, bottom to top
  function flats(parent, names) {
    var mid = BP([BW / 2, (FL[1] + FL[2]) / 2, -BD / 2])[1];
    return names.map(function (n, f) {
      var p = BP([BW / 2, (FL[f] + FL[f + 1]) / 2, -BD / 2]), y = mid + (1 - f) * 70, g = el("g", {}, parent);
      el("path", { d: "M" + (p[0] + 4).toFixed(1) + " " + p[1].toFixed(1) + "L794 " + y.toFixed(1), class: "ln" }, g);
      el("circle", { cx: p[0].toFixed(1), cy: p[1].toFixed(1), r: 4, class: "dotf" }, g);
      g.n = num(g, 800, y, n, { size: 30, h: 46, minw: 104, base: "nc-o" });
      return g;
    });
  }
  // an empty port slot (dashed), before the computer picks a number
  function slot(parent, k) {
    var p = portXY(k), w = 6 * 24 * 0.64 + 24, g = el("g", {}, parent);
    el("rect", { x: (p[0] - w).toFixed(1), y: p[1] - 19, width: w.toFixed(1), height: 38, rx: 7, class: "pslot" }, g);
    var t = el("text", { x: (p[0] - w / 2).toFixed(1), y: p[1] + 9, class: "pslot-t", "data-layout-allow-overlap": "" }, g);
    t.textContent = ":?";
    return g;
  }
  // the reply: the series' solid cube with its port tag riding above it
  function parcel(parent, tag) {
    var g = el("g", { opacity: 0 }, parent);
    G.solid(g, G.box(G.iso({ ox: 0, oy: 10, k: 1 }), [-10, 0, -10], [20, 20, 20]));
    g.tag = chip(g, 0, -36, tag, { align: "mid", size: 22, h: 34, pad: 10 });
    return g;
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, t);
  }
  function popIn(tl, node, t) {
    tl.fromTo(node, { opacity: 0, scale: 0.6, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, t);
  }
  function pulse(tl, node, t, s) {
    s = s || 1.1;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  function light(tl, n, t) {
    tl.fromTo(n.lit, { opacity: 0 }, { opacity: 1, duration: 0.25, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(n.dim, { opacity: 1 }, { opacity: 0, duration: 0.25, immediateRender: false }, t);
    pulse(tl, n, t, 1.08);
  }
  return { chip: chip, num: num, laptop: laptop, portXY: portXY, portChip: portChip, server: server, srvPort: srvPort,
    link: link, building: building, plate: plate, flats: flats, slot: slot, parcel: parcel, pop: pop, popIn: popIn,
    pulse: pulse, light: light, LX: LX, LY: LY, SW: SW, SH: SH, ROWY: ROWY, SX: SX, SPX: SPX, PW: PW };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): one laptop, one IP, three apps. How does each app get its own data?", body='''
          var top = el("g", { transform: "translate(540 1243) scale(1.12) translate(-540 -1243)" }, svg);
          var lap = PT.laptop(top, 370, 1115);
          var ask = PT.chip(svg, 540, 1035, "ONE IP · MANY APPS", { align: "mid", size: 30, h: 54, pad: 18 });
          var ip = PT.chip(svg, 540, 1445, "IP 192.0.2.10", { align: "mid", size: 28, h: 48, cls: "nc-o" });
          PT.pulse(tl, ip, C.one - 0.05, 1.1);
          PT.pulse(tl, lap.tiles[0], C.browser - 0.05, 1.06);
          PT.pulse(tl, lap.tiles[1], C.spotify - 0.05, 1.06);
          PT.pulse(tl, lap.tiles[2], C.whatsapp - 0.05, 1.06);
''')
FR["02-ip"] = dict(note="The IP address finds the device, like the street address of a building.", body='''
          var top = el("g", {}, svg);
          PT.building(top);
          var plate = PT.plate(svg, "203.0.113.7");
          PT.pop(tl, plate, Math.max(0.05, C.ip - 0.15));
          var def = PT.chip(svg, 540, 1035, "IP ADDRESS → THE DEVICE", { align: "mid", size: 28, h: 50, pad: 18 });
          PT.pop(tl, def, C.device - 0.12);
          var like = PT.chip(svg, 540, 1480, "LIKE A STREET ADDRESS", { align: "mid", size: 28, h: 48, cls: "nc-o" });
          PT.pop(tl, like, C.street - 0.12);
''')
FR["03-port"] = dict(note="The port finds the app inside it, like a flat number. Websites listen on port 443.", body='''
          var top = el("g", {}, svg);
          PT.building(top);
          PT.plate(svg, "203.0.113.7", true);
          var f = PT.flats(svg, ["22", "80", "443"]);
          var def = PT.chip(svg, 540, 1035, "PORT → THE APP", { align: "mid", size: 28, h: 50, pad: 18 });
          PT.pop(tl, def, Math.max(0.05, C.port - 0.12));
          var like = PT.chip(svg, 540, 1480, "LIKE A FLAT NUMBER", { align: "mid", size: 28, h: 48, cls: "nc-o" });
          PT.pop(tl, like, C.flat - 0.12);
          // "Websites listen on port 443": the top flat lights
          PT.light(tl, f[2].n, C.websites - 0.1);
''')
FR["04-temp"] = dict(note="Your side needs a port too: your computer picks a temporary one for each connection.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg);
          var lap = PT.laptop(top, PT.LX, PT.LY, { dim: [false, true, true] });
          PT.server(top);
          PT.srvPort(top);
          var slot = PT.slot(svg, 0);
          PT.pop(tl, slot, C.port - 0.12);
          var pick = PT.chip(svg, 540, 1035, "PICKED BY YOUR COMPUTER", { align: "mid", size: 28, h: 50, cls: "nc-o" });
          PT.pop(tl, pick, C.computer - 0.12);
          var mine = PT.portChip(svg, 0, ":51734");
          mine.querySelector("text").setAttribute("data-layout-allow-overlap", "");
          tl.fromTo(slot, { opacity: 1 }, { opacity: 0, duration: 0.15, immediateRender: false }, C.temporary - 0.12);
          PT.popIn(tl, mine, C.temporary - 0.12);
          // the port number is an example: the note sits on the browser's row, just outside the laptop
          var ex = el("text", { x: PT.LX + PT.SW + 18, y: PT.ROWY - 18, class: "pnote" }, svg);
          ex.textContent = "(EXAMPLE)";
          PT.pop(tl, ex, C.temporary);
          var line = PT.link(lines);
          G.draw(tl, line, C.connection - 0.2, 0.4);
''')
FR["05-tuple"] = dict(note="Each connection is four numbers: your IP and port, the server's IP and port.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg);
          PT.laptop(top, PT.LX, PT.LY, { dim: [false, true, true] });
          PT.server(top);
          PT.link(lines);
          var p = PT.portXY(0);
          var n1 = PT.num(svg, PT.LX + PT.SW / 2, 1418, "IP 192.0.2.10", { align: "mid", size: 26, h: 44 });
          var n2 = PT.num(svg, p[0], p[1], ":51734", { align: "end", size: 24, h: 38, pad: 12 });
          var n3 = PT.num(svg, PT.SX, 1418, "IP 203.0.113.7", { align: "mid", size: 26, h: 44 });
          var n4 = PT.num(svg, PT.SPX, PT.ROWY, ":443", { align: "end", size: 24, h: 38, pad: 12 });
          var four = PT.chip(svg, 540, 1035, "4 NUMBERS = 1 CONNECTION", { align: "mid", size: 28, h: 50, cls: "nc-o" });
          PT.pop(tl, four, C.four - 0.12);
          PT.light(tl, n1, C.your - 0.1);
          PT.light(tl, n2, C.port - 0.1);
          PT.light(tl, n3, C.servers - 0.1);
          PT.light(tl, n4, C.port2 - 0.1);
          var ex = el("text", { x: 540, y: 1494, class: "pnote mid" }, svg);
          ex.textContent = "EXAMPLE NUMBERS";
''')
FR["06-app"] = dict(note="A reply arrives tagged with your port; the computer reads it and hands the data to that app.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), mv = el("g", {}, svg);
          var lap = PT.laptop(top, PT.LX, PT.LY, { dim: [false, true, true] });
          var T = lap.tiles;
          PT.server(top);
          PT.srvPort(top);
          PT.link(lines);
          var mine = PT.portChip(T[0], 0, ":51734");
          PT.portChip(T[1], 1, ":52611", "nc-o");
          PT.portChip(T[2], 2, ":50388", "nc-o");
          // the reply rides the connection from the server to your laptop, its port on a tag
          var pk = PT.parcel(mv, ":51734");
          var t0 = Math.max(0.05, C.reply - 0.45), x0 = PT.SPX - PT.PW - 30, x1 = PT.LX + PT.SW + 64;
          tl.fromTo(pk, { x: x0, y: PT.ROWY, opacity: 0 }, { opacity: 1, duration: 0.12, immediateRender: false }, t0);
          tl.fromTo(pk, { x: x0, y: PT.ROWY }, { x: x1, y: PT.ROWY, duration: 0.7, ease: "power2.inOut", immediateRender: false }, t0);
          // the computer reads the port: the tag and the browser's port match
          PT.pulse(tl, pk.tag, C.port - 0.1, 1.15);
          PT.pulse(tl, mine, C.port - 0.1, 1.15);
          // and hands the data to that app
          tl.fromTo(pk, { x: x1, opacity: 1 }, { x: x1 - 40, opacity: 0, duration: 0.3, ease: "power2.in", immediateRender: false }, C.hands - 0.1);
          tl.fromTo(T[0].lit, { opacity: 0 }, { opacity: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, C.hands + 0.05);
          PT.pulse(tl, T[0], C.app - 0.05, 1.04);
''')

CSS = '''
.tile { fill: #0b0b0b; stroke: #8c8c8a; stroke-width: 2.4; }
.tile-t { font: 500 24px "Geist Mono", monospace; fill: #f2f2f0; letter-spacing: 0.1em; }
.tile-lit { fill: #f2f2f0; stroke: #f2f2f0; stroke-width: 2.4; }
.tile-lt { font: 600 24px "Geist Mono", monospace; fill: #050505; letter-spacing: 0.1em; }
.nc { fill: #f2f2f0; }
.nc-t { font: 500 26px "Geist Mono", monospace; fill: #050505; letter-spacing: 0.04em; }
.nc-o { fill: #050505; stroke: #f2f2f0; stroke-width: 2.4; }
.nc-o-t { font: 500 26px "Geist Mono", monospace; fill: #f2f2f0; letter-spacing: 0.04em; }
.nc-d { fill: #050505; stroke: #4a4a48; stroke-width: 2.2; }
.nc-d-t { font: 500 26px "Geist Mono", monospace; fill: #6e6e6c; letter-spacing: 0.04em; }
.pslot { fill: none; stroke: #8c8c8a; stroke-width: 2.4; stroke-dasharray: 7 7; }
.pslot-t { font: 600 24px "Geist Mono", monospace; fill: #8c8c8a; text-anchor: middle; }
.win { fill: none; stroke: #5e5e5c; stroke-width: 2; stroke-linejoin: round; }
.door { fill: none; stroke: #f2f2f0; stroke-width: 2.6; stroke-linejoin: round; stroke-linecap: round; }
.pnote { font: 400 22px "Geist Mono", monospace; fill: #8c8c8a; letter-spacing: 0.1em; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"one": "one", "ip": "ip", "browser": "browser", "spotify": "spotify",
                                  "whatsapp": "whatsapp", "own": "own"}, {}),
    ("f02-ip", "02-ip.html", {"ip": "ip", "address": "address", "device": "device", "street": "street",
                              "building": "building"}, {}),
    ("f03-port", "03-port.html", {"port": "port", "app": "app", "inside": "inside", "flat": "flat",
                                  "websites": "websites", "port2": "port", "r443": "443"}, {}),
    ("f04-temp", "04-temp.html", {"side": "side", "port": "port", "computer": "computer", "picks": "picks",
                                  "temporary": "temporary", "each": "each", "connection": "connection"}, {}),
    ("f05-tuple", "05-tuple.html", {"connection": "connection", "four": "four", "numbers": "numbers", "your": "your",
                                    "ip": "ip", "port": "port", "servers": "server's", "ip2": "ip", "port2": "port"}, {}),
    ("f06-app", "06-app.html", {"reply": "reply", "arrives": "arrives", "computer": "computer", "reads": "reads",
                                "port": "port", "hands": "hands", "data": "data", "app": "app"}, {}),
    ("f07-recap", "07-recap.html", {"ip": "ip", "building": "building", "port": "port", "flat": "flat",
                                    "every": "every", "reply": "reply", "finds": "finds", "app": "app"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n23": "twenty-three"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"one", "ip", "browser", "spotify", "whatsapp", "own"},
    {"ip", "address", "device", "street", "building"},
    {"port", "app", "flat", "number", "443"},
    {"side", "port", "computer", "temporary", "connection"},
    {"connection", "four", "numbers", "ip", "port", "server's"},
    {"reply", "reads", "port", "app"},
    {"ip", "building", "port", "flat", "reply", "app"},
    {"save", "follow", "part", "twenty-three"},
]

EPISODE = "22"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["IP", "PORT", "TEMP", "TUPLE", "APP"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip shows the stage names from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in
                           enumerate(["IP ADDRESS", "PORT", "YOUR PORT", "FOUR NUMBERS", "THE RIGHT APP"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("ip", 0), ("port", 1), ("app", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
# The third name lights on "Every" (its sentence starts) and the summary pill lands on "finds", so each holds long
# enough to read before the panel leaves.
write_recap(EP, ["IP = BUILDING", "PORT = FLAT", "REPLY → ITS APP"], ["ip", "port", "every"],
            "EVERY REPLY FINDS ITS APP", "finds")
write_close(EP, 23, "twenty-three")
configure_build(EP, CONFIG)
add_css(EP, CSS)
print("ep22 templates written")
