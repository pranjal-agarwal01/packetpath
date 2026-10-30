import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css

EP = "sd26-meta-outage"

# Facts follow Meta's public postmortem ("More details about the October 4 outage", engineering.fb.com,
# 2021-10-05). The command's exact text was never published, so the terminal line is labelled PARAPHRASED;
# no duration beyond "for hours".
SCENE = r'''// Episode 26's picture (Meta's 4 Oct 2021 outage, simplified): three data centers as wireframe cubes joined
// by the BACKBONE, an audit tool that should have stopped the command, the DNS servers that announce routes
// to THE INTERNET, a phone that can't look facebook.com up, and an engineer who has to go on site.
var MO = (function () {
  var el = G.el;
  var TRI = [[290, 1455], [790, 1455], [540, 1325]], TS = 70;
  var LINKS = [[0, 2], [2, 1], [0, 1]];

  function seg(parent, a, b, cls) {
    return el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: cls || "ln" }, parent);
  }
  // a data center (or server): wireframe cube with filled faces; g.hi is a bright copy, g.lab its label
  function dc(parent, x, y, s, label, cls) {
    var g = el("g", {}, parent), B = G.box(G.iso({ ox: x, oy: y, k: 1 }), [-s / 2, 0, -s / 2], [s, s, s]);
    G.wire(el("g", {}, g), B, { fill: true });
    var hi = el("g", { class: "hi", opacity: 0 }, g);
    G.wire(hi, B, { fill: true });
    if (label) { g.lab = el("text", { x: x, y: y + s * 0.33 + 44, class: cls || "lab-fg mid" }, g); g.lab.textContent = label; }
    g.hi = hi;
    return g;
  }
  function centre(p) { return [p[0], p[1] - Math.round(TS * 0.44)]; }
  // the backbone: three data centers in a triangle, every pair linked. Lines first, cubes on top.
  // Each link has .base (grey), .on (bright copy) and .dead (dashed, broken in the middle).
  function backbone(parent, lit) {
    var g = el("g", {}, parent), lines = el("g", {}, g), top = el("g", {}, g);
    var links = LINKS.map(function (p) {
      var a = centre(TRI[p[0]]), b = centre(TRI[p[1]]), l = el("g", {}, lines);
      l.base = seg(l, a, b, "ln");
      l.on = seg(l, a, b, "ln-fg");
      l.on.setAttribute("opacity", lit ? 1 : 0);
      var dx = b[0] - a[0], dy = b[1] - a[1], n = Math.sqrt(dx * dx + dy * dy), q = 24 / n;
      var m0 = [a[0] + dx * (0.5 - q), a[1] + dy * (0.5 - q)], m1 = [a[0] + dx * (0.5 + q), a[1] + dy * (0.5 + q)];
      l.dead = el("path", { d: "M" + a[0] + " " + a[1] + "L" + m0[0].toFixed(1) + " " + m0[1].toFixed(1) + "M" + m1[0].toFixed(1) + " " + m1[1].toFixed(1) + "L" + b[0] + " " + b[1], class: "cut-l", opacity: 0 }, l);
      return l;
    });
    var cubes = TRI.map(function (p) { return dc(top, p[0], p[1], TS); });
    var lab = el("text", { x: 540, y: 1396, class: lit ? "lab-fg mid" : "lab mid" }, g);
    lab.textContent = "BACKBONE";
    return { g: g, links: links, cubes: cubes, lab: lab };
  }
  // an app tile, drawn offline: dashed card, the app's name as plain text, and an OFFLINE status row
  function tile(parent, cx, cy, name) {
    var g = el("g", {}, parent), w = 240, h = 150;
    el("rect", { x: cx - w / 2, y: cy - h / 2, width: w, height: h, rx: 16, class: "tile" }, g);
    el("text", { x: cx, y: cy - 10, class: "tile-t" }, g).textContent = name;
    el("circle", { cx: cx - 63, cy: cy + 27, r: 6, class: "off-d" }, g);
    el("text", { x: cx - 44, y: cy + 35, class: "off-t" }, g).textContent = "OFFLINE";
    return g;
  }
  // a terminal window: title bar with three dots and a small note, then one command line
  function term(parent, x0, y0, w, h, cmd, note) {
    var g = el("g", {}, parent);
    el("rect", { x: x0, y: y0, width: w, height: h, rx: 14, class: "card-fg" }, g);
    el("path", { d: "M" + x0 + " " + (y0 + 34) + "H" + (x0 + w), class: "ln" }, g);
    [0, 1, 2].forEach(function (k) { el("circle", { cx: x0 + 24 + k * 20, cy: y0 + 17, r: 5, class: "dotf" }, g); });
    if (note) el("text", { x: x0 + w - 22, y: y0 + 25, class: "note end" }, g).textContent = note;
    el("text", { x: x0 + 30, y: y0 + h - 26, class: "cmd-p" }, g).textContent = ">";
    el("text", { x: x0 + 76, y: y0 + h - 26, class: "cmd" }, g).textContent = cmd;
    return g;
  }
  // a shield with a check mark (the audit tool); g.tick and g.crack switch it to broken
  function shield(parent, x, y) {
    var g = el("g", {}, parent);
    el("path", { d: "M" + x + " " + (y - 54) + "L" + (x + 44) + " " + (y - 38) + "V" + (y + 2) + "Q" + (x + 44) + " " + (y + 40) + " " + x + " " + (y + 56) + "Q" + (x - 44) + " " + (y + 40) + " " + (x - 44) + " " + (y + 2) + "V" + (y - 38) + "Z", class: "shield" }, g);
    g.tick = el("path", { d: "M" + (x - 17) + " " + (y + 1) + "L" + (x - 5) + " " + (y + 14) + "L" + (x + 19) + " " + (y - 13), class: "shield-m" }, g);
    g.crack = el("path", { d: "M" + (x + 5) + " " + (y - 50) + "L" + (x - 9) + " " + (y - 22) + "L" + (x + 9) + " " + (y + 2) + "L" + (x - 7) + " " + (y + 28) + "L" + (x + 3) + " " + (y + 52), class: "crack" }, g);
    return g;
  }
  // a cloud outline: flat base, three bumps
  function cloud(parent, cx, cy, cls) {
    var d = "M" + (cx - 95) + " " + (cy + 35) + "H" + (cx + 95) +
      "A40 40 0 0 0 " + (cx + 62) + " " + (cy - 18) +
      "A54 54 0 0 0 " + (cx - 30) + " " + (cy - 36) +
      "A46 46 0 0 0 " + (cx - 95) + " " + (cy + 35) + "Z";
    return el("path", { d: d, class: cls || "cloud" }, parent);
  }
  function phone(parent, x, y) {
    var g = el("g", {}, parent);
    el("rect", { x: x - 48, y: y - 78, width: 96, height: 156, rx: 16, class: "card-fg" }, g);
    el("path", { d: "M" + (x - 16) + " " + (y + 60) + "H" + (x + 16), class: "ln" }, g);
    return g;
  }
  // a speech bubble sized for Geist Mono with its letter-spacing, tail at the lower left
  function bubble(parent, x, y, text, size) {
    size = size || 30;
    var w = text.length * size * 0.64 + 44, h = size + 30, g = el("g", {}, parent);
    el("path", { d: "M" + (x + 26) + " " + (y + h / 2 - 2) + "l8 18l10 -18z", class: "pill" }, g);
    el("rect", { x: x, y: y - h / 2, width: w, height: h, rx: h / 2, class: "pill" }, g);
    var t = el("text", { x: x + 22, y: y + size * 0.36, class: "pill-t" }, g);
    t.setAttribute("style", "font-size:" + size + "px");
    t.textContent = text;
    return g;
  }
  // a rack of three servers, status lights on (they kept running)
  function rack(parent, x0, y0) {
    var g = el("g", {}, parent);
    for (var k = 0; k < 3; k++) {
      var y = y0 + k * 70;
      el("rect", { x: x0, y: y, width: 220, height: 56, rx: 8, class: "card" }, g);
      el("circle", { cx: x0 + 30, cy: y + 28, r: 8, class: "led" }, g);
      el("path", { d: "M" + (x0 + 150) + " " + (y + 21) + "H" + (x0 + 194) + "M" + (x0 + 150) + " " + (y + 35) + "H" + (x0 + 194), class: "ln-dim" }, g);
    }
    return g;
  }
  function laptop(parent, x, y) {
    var g = el("g", {}, parent);
    el("rect", { x: x - 75, y: y - 52, width: 150, height: 96, rx: 8, class: "card-fg" }, g);
    el("path", { d: "M" + (x - 98) + " " + (y + 56) + "H" + (x + 98) + "L" + (x + 84) + " " + (y + 44) + "H" + (x - 84) + "Z", class: "card-fg" }, g);
    return g;
  }
  // a person: head and shoulders, standing on (x, y + 58)
  function person(parent, x, y) {
    var g = el("g", {}, parent);
    el("circle", { cx: x, cy: y - 46, r: 24, class: "usr-h" }, g);
    el("path", { d: "M" + (x - 46) + " " + (y + 58) + "V" + (y + 34) + "Q" + (x - 46) + " " + (y - 8) + " " + x + " " + (y - 8) + "Q" + (x + 46) + " " + (y - 8) + " " + (x + 46) + " " + (y + 34) + "V" + (y + 58), class: "usr-b" }, g);
    return g;
  }
  function cross(parent, x, y, r) {
    r = r || 18;
    var a = Math.round(r * 0.4), g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", {}, g);
    el("circle", { r: r, class: "x-c" }, i);
    el("path", { d: "M" + (-a) + " " + (-a) + "L" + a + " " + a + "M" + a + " " + (-a) + "L" + (-a) + " " + a, class: "x-m" }, i);
    return i;
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, t);
  }
  function popIn(tl, node, t) {
    tl.fromTo(node, { opacity: 0, scale: 0.4, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, t);
  }
  function fade(tl, node, t, a, b, d) {
    tl.fromTo(node, { opacity: a }, { opacity: b, duration: d || 0.3, ease: "power2.out", immediateRender: false }, t);
  }
  function punch(tl, node, t, s) {
    s = s || 1.08;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  return { el: el, seg: seg, dc: dc, backbone: backbone, tile: tile, term: term, shield: shield, cloud: cloud,
    phone: phone, bubble: bubble, rack: rack, laptop: laptop, person: person, cross: cross,
    pop: pop, popIn: popIn, fade: fade, punch: punch };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): three apps offline, one command, not a hack. Everything is on screen at frame 1.", body='''
          var top = el("g", {}, svg);
          var tiles = [["FACEBOOK", 270], ["INSTAGRAM", 540], ["WHATSAPP", 810]].map(function (a) {
            return MO.tile(top, a[1], 1262, a[0]);
          });
          var head = G.pill(svg, 540, 1078, "NOT A HACK · ONE COMMAND", { align: "mid", size: 30, h: 54 });
          var date = el("text", { x: 150, y: 1452, class: "lab-fg" }, svg);
          date.textContent = "OCT 4, 2021";
          G.pill(svg, 930, 1443, "SOURCE: META POSTMORTEM", { align: "end", size: 22, h: 38, outline: true });
          // only gentle punches on the spoken words; nothing fades in (frame 1 is the cover)
          MO.punch(tl, head, Math.max(0.05, C.hack - 0.05), 1.06);
          MO.punch(tl, head, Math.max(0.05, C.command - 0.05), 1.06);
          MO.punch(tl, tiles[0], C.facebook - 0.05, 1.06);
          MO.punch(tl, tiles[1], C.instagram - 0.05, 1.06);
          MO.punch(tl, tiles[2], C.whatsapp - 0.05, 1.06);
''')
FR["02-command"] = dict(note="Routine maintenance; a command goes out to check the backbone's capacity (paraphrased).", body='''
          var bb = MO.backbone(svg, false);
          var maint = G.pill(svg, 540, 1020, "ROUTINE MAINTENANCE", { align: "mid", size: 28, outline: true });
          MO.pop(tl, maint, Math.max(0.05, C.maintenance - 0.1));
          var t = MO.term(svg, 180, 1080, 720, 110, "check backbone capacity", "(PARAPHRASED)");
          MO.pop(tl, t, C.command - 0.12);
          // the command's target: the backbone links light up
          bb.links.forEach(function (l, k) { MO.fade(tl, l.on, C.backbone - 0.1 + k * 0.08, 0, 1); });
          tl.fromTo(bb.lab, { fill: "#8c8c8a" }, { fill: "#f2f2f0", duration: 0.3, immediateRender: false }, C.backbone - 0.1);
''')
FR["03-cut"] = dict(note="Instead it cuts every link in the backbone; the audit tool meant to stop it had a bug.", body='''
          var bb = MO.backbone(svg, true);
          // every link breaks, one per spoken word: "cut", "every", "link"
          [C.cut, C.every, C.link].forEach(function (t, k) {
            var l = bb.links[k];
            tl.fromTo([l.base, l.on], { opacity: 1 }, { opacity: 0, duration: 0.25, immediateRender: false }, t - 0.06);
            MO.fade(tl, l.dead, t - 0.06, 0, 1, 0.25);
          });
          // with every link gone, the backbone's name goes grey too
          tl.fromTo(bb.lab, { fill: "#f2f2f0" }, { fill: "#8c8c8a", duration: 0.3, immediateRender: false }, C.link + 0.15);
          var tool = el("g", {}, svg);
          var sh = MO.shield(tool, 370, 1114);
          el("text", { x: 446, y: 1094, class: "lab-fg" }, tool).textContent = "AUDIT TOOL";
          el("text", { x: 446, y: 1136, class: "lab sm" }, tool).textContent = "MEANT TO STOP IT";
          MO.pop(tl, tool, C.tool - 0.15);
          var bug = G.pill(svg, 666, 1084, "BUG", { size: 28, h: 46 });
          MO.popIn(tl, bug, C.had - 0.1);
          MO.fade(tl, sh.tick, C.bug - 0.12, 1, 0, 0.2);
          G.draw(tl, sh.crack, C.bug - 0.12, 0.3);
''')
FR["04-dns"] = dict(note="Cut off from the data centers, the DNS servers, by design, stop announcing their routes (BGP).", body='''
          var lines = el("g", {}, svg), routes = el("g", {}, svg), top = el("g", {}, svg);
          // the link back to the data centers is already cut
          MO.seg(lines, [250, 1202], [430, 1212], "cut-l");
          var dcs = MO.dc(top, 200, 1230, 64, "DATA CENTERS", "lab mid sm");
          dcs.setAttribute("opacity", 0.55);
          MO.cross(svg, 340, 1207, 18);
          var dns = MO.dc(top, 480, 1260, 96, "DNS SERVERS");
          MO.fade(tl, dns.hi, C.dns - 0.1, 0, 1);
          // route announcements fanning out to the internet
          MO.cloud(svg, 820, 1230);
          var net = el("text", { x: 820, y: 1314, class: "lab mid sm" }, svg);
          net.textContent = "THE INTERNET";
          // tips sit on an arc 18 px outside the cloud's left bump (centre 757 1229, radius 48)
          var o = [540, 1224], ends = [[700, 1196], [691, 1229], [700, 1262]], arrows = [];
          ends.forEach(function (e) {
            var p = MO.seg(routes, o, e, "ln-fg");
            var h = G.arrowHead(routes, e[0], e[1], Math.atan2(e[1] - o[1], e[0] - o[0]), "ln-fg");
            arrows.push([p, h]);
          });
          var rl = el("text", { x: 640, y: 1162, class: "lab-fg mid sm" }, routes);
          rl.textContent = "ROUTES";
          var dz = G.pill(svg, 540, 1440, "BY DESIGN: STOP ANNOUNCING ROUTES (BGP)", { align: "mid", size: 24, h: 44 });
          MO.pop(tl, dz, C.design - 0.12);
          // "stopped announcing their routes": every route pulls back into the DNS servers
          arrows.forEach(function (a, k) {
            var t = C.stopped - 0.1 + k * 0.12, len = a[0].getTotalLength();
            MO.fade(tl, a[1], t, 1, 0, 0.12);
            tl.fromTo(a[0], { attr: { "stroke-dasharray": len + " " + len, "stroke-dashoffset": 0 } },
              { attr: { "stroke-dashoffset": len }, duration: 0.5, ease: "power2.in", immediateRender: false }, t);
          });
          MO.fade(tl, rl, C.stopped + 0.2, 1, 0, 0.4);
''')
FR["05-dark"] = dict(note="Nobody can look up Facebook's addresses; the servers keep running, just unreachable.", body='''
          MO.bubble(svg, 110, 1100, "facebook.com → ?", 30);
          MO.phone(svg, 200, 1298);
          el("path", { d: "M540 1056V1478", class: "wall" }, svg);
          var srv = el("text", { x: 815, y: 1140, class: "lab mid" }, svg);
          srv.textContent = "SERVERS";
          var r = MO.rack(svg, 705, 1170);
          var no = G.pill(svg, 200, 1438, "NO ANSWER", { align: "mid", size: 26, h: 44, outline: true });
          MO.pop(tl, no, C.nobody - 0.1);
          var run = el("text", { x: 815, y: 1424, class: "lab-fg mid" }, svg);
          run.textContent = "RUNNING";
          MO.pop(tl, run, C.running - 0.12);
          MO.punch(tl, r, C.running - 0.05, 1.04);
          var un = G.pill(svg, 540, 1275, "UNREACHABLE", { align: "mid", size: 28 });
          MO.popIn(tl, un, C.just - 0.05);
''')
FR["06-onsite"] = dict(note="Their own remote tools were down too, so engineers went to the data centers in person.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg);
          var link = MO.seg(lines, [320, 1204], [640, 1204], "ln");
          var dead = MO.seg(lines, [320, 1204], [640, 1204], "cut-l");
          dead.setAttribute("opacity", 0);
          var lap = MO.laptop(top, 230, 1200);
          var tl0 = el("text", { x: 230, y: 1312, class: "lab mid sm" }, top);
          tl0.textContent = "REMOTE TOOLS";
          var dc = MO.dc(top, 680, 1260, 100, "DATA CENTER");
          var x = MO.cross(svg, 230, 1196, 24);
          MO.popIn(tl, x, C.tools - 0.1);
          MO.fade(tl, link, C.tools - 0.05, 1, 0, 0.25);
          MO.fade(tl, dead, C.tools - 0.05, 0, 1, 0.25);
          MO.fade(tl, lap, C.down - 0.1, 1, 0.45);
          var eng = MO.person(svg, 870, 1210);
          tl.fromTo(eng, { opacity: 0, x: -24 }, { opacity: 1, x: 0, duration: 0.45, ease: "power3.out" }, C.engineers - 0.12);
          var fix = G.pill(svg, 540, 1440, "FIXED ON SITE", { align: "mid", size: 28 });
          MO.pop(tl, fix, C.go - 0.1);
''')

CSS = '''
.tile { fill: #0b0b0b; stroke: #8c8c8a; stroke-width: 2.6; stroke-dasharray: 10 9; }
.tile-t { font: 600 32px "Geist Mono", monospace; fill: #d8d8d6; text-anchor: middle; letter-spacing: 0.02em; }
.off-t { font: 500 22px "Geist Mono", monospace; fill: #8c8c8a; letter-spacing: 0.12em; }
.off-d { fill: none; stroke: #8c8c8a; stroke-width: 2.4; }
.cut-l { stroke: #6e6e6c; stroke-width: 2.4; stroke-dasharray: 7 9; stroke-linecap: round; fill: none; }
.cmd { font: 500 36px "Geist Mono", monospace; fill: #f2f2f0; letter-spacing: 0.01em; }
.cmd-p { font: 500 36px "Geist Mono", monospace; fill: #8c8c8a; }
.note { font: 500 22px "Geist Mono", monospace; fill: #8c8c8a; letter-spacing: 0.08em; }
.shield { fill: #0b0b0b; stroke: #f2f2f0; stroke-width: 3; stroke-linejoin: round; }
.shield-m { stroke: #f2f2f0; stroke-width: 4; fill: none; stroke-linecap: round; stroke-linejoin: round; }
.crack { stroke: #f2f2f0; stroke-width: 3.4; fill: none; stroke-linecap: round; stroke-linejoin: round; }
.cloud { fill: #0b0b0b; stroke: #f2f2f0; stroke-width: 3; stroke-linejoin: round; }
.wall { stroke: #8c8c8a; stroke-width: 4; stroke-dasharray: 16 12; stroke-linecap: round; fill: none; }
.led { fill: #f2f2f0; }
.sm { font-size: 24px; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"hack": "hack", "command": "command", "facebook": "facebook",
                                  "instagram": "instagram", "whatsapp": "whatsapp", "hours": "hours"}, {}),
    ("f02-command", "02-command.html", {"october": "october", "routine": "routine", "maintenance": "maintenance",
                                        "command": "command", "check": "check", "backbone": "backbone",
                                        "capacity": "capacity"}, {}),
    ("f03-cut", "03-cut.html", {"cut": "cut", "every": "every", "link": "link", "backbone": "backbone", "tool": "tool",
                                "stop": "stop", "had": "had", "bug": "bug"}, {}),
    ("f04-dns", "04-dns.html", {"cut": "cut", "data": "data", "dns": "dns", "servers": "servers", "design": "design",
                                "stopped": "stopped", "announcing": "announcing", "routes": "routes"}, {}),
    ("f05-dark", "05-dark.html", {"nobody": "nobody", "look": "look", "addresses": "addresses", "servers": "servers",
                                  "running": "running", "just": "just", "unreachable": "unreachable"}, {}),
    ("f06-onsite", "06-onsite.html", {"tools": "tools", "down": "down", "engineers": "engineers", "go": "go",
                                      "data": "data", "centers": "centers", "person": "person"}, {}),
    ("f07-recap", "07-recap.html", {"command": "command", "check": "check", "dns": "dns", "test": "test"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n27": "twenty-seven"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"hack", "command", "facebook", "instagram", "whatsapp"},
    {"2021", "maintenance", "command", "backbone", "capacity"},
    {"cut", "every", "link", "tool", "bug"},
    {"cut", "off", "dns", "design", "routes"},
    {"nobody", "addresses", "running", "unreachable"},
    {"tools", "down", "engineers", "person"},
    {"command", "buggy", "check", "dns", "dark", "test"},
    {"save", "follow", "part", "twenty-seven"},
]

EPISODE = "26"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["CMD", "CUT", "DNS", "DARK", "ONSITE"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in
                           enumerate(["THE COMMAND", "BACKBONE CUT", "DNS WITHDRAWS", "UNREACHABLE", "ON SITE"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("command", 0), ("check", 1), ("dns", 2)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["ONE COMMAND", "BUGGY CHECK", "DNS WENT DARK"], ["command", "check", "dns"],
            "TEST YOUR SAFETY CHECKS", "test")
write_close(EP, 27, "twenty-seven")
configure_build(EP, CONFIG)
add_css(EP, CSS)
print("ep26 templates written")
