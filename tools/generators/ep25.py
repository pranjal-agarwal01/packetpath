import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css

EP = "sd25-google-search"

SCENE = r'''// Episode 25's picture (simplified, from Google Search Central's guide to how Search works): a search box,
// pages drawn as outlines with a folded corner, GOOGLEBOT as a wireframe cube, a browser window, and the index
// as a database cylinder. White means "the thing being talked about". No logos or brand colours.
var GS = (function () {
  var el = G.el;

  function at(t) { return Math.max(0.05, t); }
  function seg(parent, a, b, cls) {
    return el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: cls || "ln" }, parent);
  }
  function arrow(parent, a, b, cls) {
    var g = el("g", {}, parent);
    g.line = seg(g, a, b, cls || "ln-fg");
    g.head = G.arrowHead(g, b[0], b[1], Math.atan2(b[1] - a[1], b[0] - a[0]), cls || "ln-fg");
    return g;
  }
  // a search box: a rounded field, a magnifier and the query
  function search(parent, cx, cy, w, h, q, size) {
    var g = el("g", {}, parent), x0 = cx - w / 2, mx = x0 + h / 2 + 6, my = cy - 4;
    el("rect", { x: x0, y: cy - h / 2, width: w, height: h, rx: h / 2, class: "card-fg" }, g);
    el("circle", { cx: mx, cy: my, r: 13, class: "ln-fg" }, g);
    el("path", { d: "M" + (mx + 9) + " " + (my + 9) + "L" + (mx + 19) + " " + (my + 19), class: "ln-fg" }, g);
    var t = el("text", { x: mx + 42, y: cy + size * 0.36, class: "mono-fg" }, g);
    t.setAttribute("style", "font-size:" + size + "px");
    t.textContent = q;
    return g;
  }
  // a web page: an outline with a folded corner and four text lines; o.lit draws it white
  function page(parent, cx, cy, o) {
    o = o || {};
    var w = o.w || 130, h = o.h || 164, f = 30, x0 = cx - w / 2, y0 = cy - h / 2, x1 = cx + w / 2, y1 = cy + h / 2;
    var g = el("g", {}, parent), c = o.lit ? "gs-pg-on" : "gs-pg";
    el("path", { d: "M" + x0 + " " + y0 + "H" + (x1 - f) + "L" + x1 + " " + (y0 + f) + "V" + y1 + "H" + x0 + "Z", class: c }, g);
    el("path", { d: "M" + (x1 - f) + " " + y0 + "V" + (y0 + f) + "H" + x1, class: c + "-f" }, g);
    g.lines = [0.55, 0.85, 0.7, 0.45].map(function (k, i) {
      var y = y0 + 52 + i * 28;
      return el("path", { d: "M" + (x0 + 22) + " " + y + "H" + (x0 + 22 + (w - 44) * k).toFixed(1), class: o.lit ? "gs-l-on" : "gs-l" }, g);
    });
    if (o.label) {
      var t = el("text", { x: cx, y: y1 + 48, class: (o.lit ? "lab-fg" : "lab") + " mid" }, g);
      t.textContent = o.label;
    }
    return g;
  }
  // a sitemap: a list card of the site's page addresses
  function sitemap(parent, cx, cy) {
    var g = el("g", {}, parent), w = 230, h = 150, x0 = cx - w / 2, y0 = cy - h / 2;
    el("rect", { x: x0, y: y0, width: w, height: h, rx: 12, class: "card-fg" }, g);
    var t = el("text", { x: cx, y: y0 + 42, class: "lab-fg mid" }, g);
    t.textContent = "SITEMAP";
    [0.75, 0.55, 0.85].forEach(function (k, i) {
      var y = y0 + 74 + i * 26;
      el("circle", { cx: x0 + 28, cy: y, r: 4, class: "dotf" }, g);
      el("path", { d: "M" + (x0 + 44) + " " + y + "H" + (x0 + 44 + (w - 70) * k).toFixed(1), class: "gs-l" }, g);
    });
    return g;
  }
  // a database cylinder: top ellipse at y, body height h; o.lit draws it white
  function cyl(parent, cx, y, rx, ry, h, o) {
    o = o || {};
    var g = el("g", {}, parent), c = o.lit ? " gs-cyl-on" : "";
    el("path", { d: "M" + (cx - rx) + " " + y + "V" + (y + h) + "A" + rx + " " + ry + " 0 0 0 " + (cx + rx) + " " + (y + h) + "V" + y + "Z", class: "cyl" + c }, g);
    [h / 3, 2 * h / 3].forEach(function (d) {
      el("path", { d: "M" + (cx - rx) + " " + (y + d) + "A" + rx + " " + ry + " 0 0 0 " + (cx + rx) + " " + (y + d), class: "cyl-band" }, g);
    });
    el("ellipse", { cx: cx, cy: y, rx: rx, ry: ry, class: "cyl-top" + c }, g);
    if (o.label) {
      var t = el("text", { x: cx, y: y + h + ry + 48, class: "lab-fg mid" }, g);
      t.textContent = o.label;
    }
    return g;
  }
  // the web, dim: a wireframe globe
  function globe(parent, cx, cy, r) {
    var g = el("g", {}, parent);
    el("circle", { cx: cx, cy: cy, r: r, class: "gs-glb" }, g);
    el("ellipse", { cx: cx, cy: cy, rx: r * 0.42, ry: r, class: "gs-glb-l" }, g);
    [-0.5, 0, 0.5].forEach(function (k) {
      var y = cy + k * r, hw = Math.sqrt(1 - k * k) * r;
      el("path", { d: "M" + (cx - hw).toFixed(1) + " " + y + "H" + (cx + hw).toFixed(1), class: "gs-glb-l" }, g);
    });
    return g;
  }
  // a wireframe cube (Googlebot); g.hi brightens it
  function cube(parent, x, y, s, label) {
    var g = el("g", {}, parent), B = G.box(G.iso({ ox: x, oy: y + s * 0.45, k: 1 }), [-s / 2, 0, -s / 2], [s, s, s]);
    G.wire(el("g", {}, g), B, { fill: true });
    var hi = el("g", { class: "hi", opacity: 0 }, g);
    G.wire(hi, B, { fill: true });
    if (label) {
      var t = el("text", { x: x, y: y + s * 0.78 + 52, class: "lab-fg mid" }, g);
      t.textContent = label;
    }
    g.hi = hi;
    return g;
  }
  // a browser window showing a rendered page: a picture block and text lines
  function browser(parent, cx, cy, w, h) {
    var g = el("g", {}, parent), x0 = cx - w / 2, y0 = cy - h / 2;
    el("rect", { x: x0, y: y0, width: w, height: h, rx: 12, class: "card-fg" }, g);
    el("path", { d: "M" + x0 + " " + (y0 + 34) + "H" + (x0 + w), class: "ln" }, g);
    [0, 1, 2].forEach(function (k) { el("circle", { cx: x0 + 22 + k * 20, cy: y0 + 17, r: 5, class: "dotf" }, g); });
    el("rect", { x: x0 + 20, y: y0 + 52, width: 70, height: 56, rx: 6, class: "gs-blk" }, g);
    [0, 1, 2].forEach(function (k) {
      el("path", { d: "M" + (x0 + 106) + " " + (y0 + 60 + k * 20) + "H" + (x0 + w - 22 - k * 26), class: "gs-l-on" }, g);
    });
    [0, 1].forEach(function (k) {
      el("path", { d: "M" + (x0 + 20) + " " + (y0 + 128 + k * 20) + "H" + (x0 + w - 22 - k * 70), class: "gs-l" }, g);
    });
    return g;
  }
  // one search result: rank number, title line, address line
  function result(parent, k, y, lit) {
    var g = el("g", {}, parent), w = [460, 400, 430][k], u = [260, 220, 240][k];
    el("circle", { cx: 290, cy: y, r: 22, class: lit ? "gs-rk-on" : "gs-rk" }, g);
    var t = el("text", { x: 290, y: y + 9, class: lit ? "gs-rk-t gs-rk-t-on" : "gs-rk-t" }, g);
    t.textContent = String(k + 1);
    el("path", { d: "M340 " + (y - 10) + "H" + (340 + w), class: lit ? "gs-res-on" : "gs-res" }, g);
    el("path", { d: "M340 " + (y + 16) + "H" + (340 + u), class: "gs-url" }, g);
    return g;
  }
  function cross(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", {}, g);
    el("circle", { r: 18, class: "x-c" }, i);
    el("path", { d: "M-7 -7L7 7M7 -7L-7 7", class: "x-m" }, i);
    return i;
  }
  function check(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", {}, g);
    el("circle", { r: 20, class: "chk-c" }, i);
    el("path", { d: "M-8 0.5L-2.5 6.5L8.5 -6", class: "chk-m" }, i);
    return i;
  }
  // a small page on the move
  function doc(parent) {
    var g = el("g", { opacity: 0 }, parent);
    el("path", { d: "M-17 -22H7L17 -12V22H-17Z", class: "doc" }, g);
    el("path", { d: "M-9 -4H9M-9 4H9M-9 12H5", class: "doc-l" }, g);
    return g;
  }
  function travel(tl, node, a, b, t, d) {
    t = at(t);
    tl.fromTo(node, { x: a[0], y: a[1], opacity: 0 }, { opacity: 1, duration: 0.08, immediateRender: false }, t);
    tl.fromTo(node, { x: a[0], y: a[1] }, { x: b[0], y: b[1], duration: d, ease: "power1.inOut", immediateRender: false }, t);
    tl.fromTo(node, { opacity: 1 }, { opacity: 0, duration: 0.1, immediateRender: false }, t + d - 0.06);
    return t + d;
  }
  function drawArrow(tl, a, t, d) {
    t = at(t);
    G.draw(tl, a.line, t, d);
    tl.fromTo(a.head, { opacity: 0 }, { opacity: 1, duration: 0.12 }, t + d - 0.08);
  }
  function show(tl, node, t, d) {
    tl.fromTo(node, { opacity: 0 }, { opacity: 1, duration: d || 0.3, immediateRender: false }, at(t));
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, at(t));
  }
  function popIn(tl, node, t) {
    tl.fromTo(node, { opacity: 0, scale: 0.4, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, at(t));
  }
  function punch(tl, node, t, s) {
    s = s || 1.1;
    t = at(t);
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  return { at: at, seg: seg, arrow: arrow, search: search, page: page, sitemap: sitemap, cyl: cyl, globe: globe,
    cube: cube, browser: browser, result: result, cross: cross, check: check, doc: doc, travel: travel,
    drawArrow: drawArrow, show: show, pop: pop, popIn: popIn, punch: punch };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): your search does not go out to the web; it goes into Google's index.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg);
          // a fork under the search box: crossed out toward the web, a solid arrow into the index
          GS.seg(lines, [492, 1102], [357, 1234], "dash");
          GS.arrow(lines, [588, 1102], [740, 1208], "ln-fg");
          var box = GS.search(top, 540, 1050, 560, 88, "how does dns work", 32);
          GS.globe(top, 300, 1290, 72);
          var web = el("text", { x: 300, y: 1428, class: "lab mid" }, top);
          web.textContent = "THE WEB";
          var idx = GS.cyl(top, 780, 1236, 92, 26, 118, { lit: true, label: "GOOGLE'S INDEX" });
          var no = GS.cross(svg, 424, 1168);
          G.pill(svg, 970, 925, "SIMPLIFIED", { align: "end", size: 22, outline: true, h: 40 });
          // frame 1 is the cover: everything above is on screen at t = 0; only pulses on the words
          GS.punch(tl, box, C.search - 0.05, 1.04);
          GS.punch(tl, no, C.web - 0.05, 1.3);
          GS.punch(tl, idx, C.index - 0.05, 1.08);
''')
FR["02-discover"] = dict(note="Google finds pages by following links from pages it knows, and from sitemaps sites send in.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg);
          var known = GS.page(top, 250, 1120, { label: "KNOWN PAGE" });
          // the link inside the known page lights up, and the arrow leaves from it
          var lk = el("path", { d: known.lines[1].getAttribute("d"), class: "gs-lnk", opacity: 0 }, known);
          var a1 = GS.arrow(lines, [326, 1120], [714, 1208], "ln-fg");
          var np = GS.page(top, 790, 1240, { lit: true, label: "NEW PAGE" });
          var sm = GS.sitemap(top, 250, 1395);
          var a2 = GS.arrow(lines, [374, 1392], [714, 1276], "ln-fg");
          GS.show(tl, lk, C.following - 0.15, 0.2);
          GS.drawArrow(tl, a1, C.following - 0.05, 0.4);
          GS.popIn(tl, np, C.links - 0.1);
          GS.pop(tl, sm, C.sitemaps - 0.15);
          GS.drawArrow(tl, a2, C.send - 0.15, 0.4);
          GS.punch(tl, np, C.send + 0.25, 1.06);
''')
FR["03-crawl"] = dict(note="Googlebot crawls: it downloads each page and runs it, like a browser would.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), mv = el("g", {}, svg);
          GS.page(top, 190, 1200, { lit: true, label: "PAGE" });
          var path = GS.seg(lines, [266, 1200], [446, 1200], "ln");
          var bot = GS.cube(top, 520, 1200, 100, "GOOGLEBOT");
          var a = GS.arrow(lines, [604, 1200], [708, 1200], "ln-fg");
          var bw = GS.browser(top, 835, 1200, 230, 170);
          var rd = el("text", { x: 835, y: 1330, class: "lab-fg mid" }, bw);
          rd.textContent = "RENDERED";
          var like = G.pill(svg, 540, 1452, "RUNS IT LIKE A BROWSER", { align: "mid", size: 28 });
          GS.popIn(tl, bot, C.googlebot - 0.15);
          G.draw(tl, path, GS.at(C.crawls - 0.1), 0.35);
          // the page is downloaded into Googlebot
          var got = GS.travel(tl, GS.doc(mv), [250, 1200], [500, 1200], C.downloads - 0.1, 0.6);
          GS.show(tl, bot.hi, got - 0.1, 0.25);
          GS.drawArrow(tl, a, C.runs - 0.15, 0.3);
          GS.popIn(tl, bw, C.runs + 0.05);
          GS.pop(tl, like, C.browser - 0.1);
''')
FR["04-index"] = dict(note="Indexing: Google works out what each page is about and stores it in a giant database.", body='''
          var top = el("g", {}, svg), mv = el("g", {}, svg);
          GS.page(top, 210, 1235, { lit: true, label: "PAGE" });
          var db = GS.cyl(top, 830, 1140, 100, 28, 150, { label: "THE INDEX" });
          var lit = GS.cyl(top, 830, 1140, 100, 28, 150, { lit: true });
          lit.setAttribute("opacity", 0);
          GS.punch(tl, db, C.indexing - 0.05, 1.05);
          // what the page is about: its topics come out of it one at a time...
          var CH = [["DNS", 1130, 1193], ["DOMAIN", 1210, 1243], ["IP ADDRESS", 1290, 1293]];
          var T = [C.works - 0.1, (C.works + C.about) / 2 - 0.1, C.about - 0.15];
          var chips = CH.map(function (c, k) {
            var p = G.pill(mv, 520, c[1], c[0], { align: "mid", size: 26, h: 46, outline: true });
            tl.fromTo(p, { x: -310, y: 1235 - c[1], opacity: 0, scale: 0.5, transformOrigin: "50% 50%" },
              { x: 0, y: 0, opacity: 1, scale: 1, duration: 0.5, ease: "power3.out" }, GS.at(T[k]));
            return p;
          });
          // ...and each lands as a row in the index
          chips.forEach(function (p, k) {
            var t = C.stores - 0.05 + k * 0.12;
            var row = el("text", { x: 830, y: CH[k][2] + 8, class: "gs-row mid", opacity: 0, "data-layout-allow-overlap": "" }, top);
            row.textContent = CH[k][0];
            tl.fromTo(p, { x: 0, y: 0, scale: 1 }, { x: 310, y: CH[k][2] - CH[k][1], scale: 0.8, duration: 0.5, ease: "power2.inOut", immediateRender: false }, t);
            tl.fromTo(p, { opacity: 1 }, { opacity: 0, duration: 0.15, immediateRender: false }, t + 0.4);
            GS.show(tl, row, t + 0.4, 0.15);
          });
          GS.show(tl, lit, C.stores + 0.4, 0.3);
          var giant = G.pill(svg, 540, 1460, "A GIANT DATABASE", { align: "mid", size: 28 });
          GS.pop(tl, giant, C.database - 0.1);
''')
FR["05-canonical"] = dict(note="Copies of the same page are grouped, and one is picked to show in results.", body='''
          var top = el("g", {}, svg);
          var pg = [300, 540, 780].map(function (x) { return GS.page(top, x, 1180); });
          var on = GS.page(top, 540, 1180, { lit: true });
          on.setAttribute("opacity", 0);
          var grp = el("rect", { x: 200, y: 1066, width: 680, height: 228, rx: 18, class: "gs-grp" }, svg);
          tl.fromTo(grp, { opacity: 0, scale: 1.05, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "power3.out" }, GS.at(C.grouped - 0.1));
          GS.show(tl, on, C.picked - 0.1, 0.25);
          tl.fromTo([pg[0], pg[2]], { opacity: 1 }, { opacity: 0.3, duration: 0.3, immediateRender: false }, GS.at(C.picked - 0.1));
          var ok = GS.check(svg, 600, 1254);
          GS.popIn(tl, ok, C.picked - 0.05);
          var shown = G.pill(svg, 540, 1420, "SHOWN IN RESULTS", { align: "mid", size: 28 });
          GS.pop(tl, shown, C.show - 0.1);
''')
FR["06-rank"] = dict(note="When you search, Google ranks the matching pages, using signals like your language and location.", body='''
          var top = el("g", {}, svg);
          var box = GS.search(top, 540, 1036, 560, 76, "how does dns work", 28);
          GS.punch(tl, box, C.search - 0.05, 1.04);
          [0, 1, 2].forEach(function (k) {
            GS.pop(tl, GS.result(top, k, 1150 + k * 84, k === 0), C.ranks - 0.1 + k * 0.2);
          });
          var sig = el("text", { x: 217, y: 1460, class: "lab" }, svg);
          sig.textContent = "SIGNALS";
          GS.pop(tl, sig, C.signals - 0.1);
          var lang = G.pill(svg, 460, 1450, "LANGUAGE", { align: "mid", size: 26, h: 46 });
          GS.pop(tl, lang, C.language - 0.1);
          var loc = G.pill(svg, 645, 1450, "LOCATION", { align: "mid", size: 26, h: 46 });
          GS.pop(tl, loc, C.location - 0.1);
          // "like" your language and location: examples, so the row says there are more
          var more = el("text", { x: 749, y: 1460, class: "lab" }, svg);
          more.textContent = "+ MORE";
          GS.pop(tl, more, C.location - 0.02);
''')

CSS = '''
/* ep25 */
.gs-pg { fill: #0b0b0b; stroke: #8c8c8a; stroke-width: 2.4; stroke-linejoin: round; }
.gs-pg-f { fill: none; stroke: #8c8c8a; stroke-width: 2.4; stroke-linejoin: round; }
.gs-pg-on { fill: #0b0b0b; stroke: #f2f2f0; stroke-width: 2.8; stroke-linejoin: round; }
.gs-pg-on-f { fill: none; stroke: #f2f2f0; stroke-width: 2.8; stroke-linejoin: round; }
.gs-l { stroke: #4a4a48; stroke-width: 6; stroke-linecap: round; fill: none; }
.gs-l-on { stroke: #8c8c8a; stroke-width: 6; stroke-linecap: round; fill: none; }
.gs-lnk { stroke: #f2f2f0; stroke-width: 6; stroke-linecap: round; fill: none; }
.gs-glb { fill: #0b0b0b; stroke: #6e6e6c; stroke-width: 2.6; }
.gs-glb-l { fill: none; stroke: #3c3c3a; stroke-width: 2; }
.gs-cyl-on { stroke: #f2f2f0; stroke-width: 3; }
.gs-row { font: 500 22px "Geist Mono", monospace; fill: #f2f2f0; letter-spacing: 0.06em; }
.gs-blk { fill: #8c8c8a; }
.gs-grp { fill: none; stroke: #f2f2f0; stroke-width: 3; stroke-dasharray: 8 8; }
.gs-rk { fill: #050505; stroke: #8c8c8a; stroke-width: 2.4; }
.gs-rk-on { fill: #f2f2f0; }
.gs-rk-t { font: 600 26px "Geist Mono", monospace; fill: #f2f2f0; text-anchor: middle; }
.gs-rk-t-on { fill: #050505; }
.gs-res { stroke: #8c8c8a; stroke-width: 8; stroke-linecap: round; fill: none; }
.gs-res-on { stroke: #f2f2f0; stroke-width: 9; stroke-linecap: round; fill: none; }
.gs-url { stroke: #3c3c3a; stroke-width: 5; stroke-linecap: round; fill: none; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"search": "search", "web": "web", "index": "index"}, {}),
    ("f02-discover", "02-discover.html", {"finds": "finds", "pages": "pages", "following": "following",
                                          "links": "links", "knows": "knows", "sitemaps": "sitemaps",
                                          "send": "send"}, {}),
    ("f03-crawl", "03-crawl.html", {"googlebot": "googlebot", "crawls": "crawls", "downloads": "downloads",
                                    "page": "page", "runs": "runs", "browser": "browser"}, {}),
    ("f04-index", "04-index.html", {"indexing": "indexing", "works": "works", "about": "about",
                                    "stores": "stores", "giant": "giant", "database": "database"}, {}),
    ("f05-canonical", "05-canonical.html", {"copies": "copies", "same": "same", "grouped": "grouped",
                                            "one": "one", "picked": "picked", "show": "show",
                                            "results": "results"}, {}),
    ("f06-rank", "06-rank.html", {"search": "search", "ranks": "ranks", "matching": "matching",
                                  "signals": "signals", "language": "language", "location": "location"}, {}),
    ("f07-recap", "07-recap.html", {"find": "find", "crawl": "crawl", "index": "index", "rank": "rank",
                                    "before": "before"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n26": "twenty-six"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"doesn't", "web", "google's", "index"},
    {"finds", "links", "knows", "sitemaps"},
    {"googlebot", "crawls", "downloads", "runs", "browser"},
    {"indexing", "about", "stores", "giant", "database"},
    {"copies", "grouped", "one", "picked", "results"},
    {"ranks", "matching", "signals", "language", "location"},
    {"find", "crawl", "index", "rank", "before"},
    {"save", "follow", "part", "twenty-six"},
]

EPISODE = "25"
# Strip labels must stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["FIND", "CRAWL", "INDEX", "DEDUPE", "RANK"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip shows the stage names from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in
                           enumerate(["DISCOVER", "CRAWL", "INDEX", "PICK ONE COPY", "RANK"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("find", 0), ("crawl", 1), ("index", 2), ("rank", 4)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
# "Most of the work happens before you even type": ranking itself happens after you type, so the pill
# says MOSTLY.
write_recap(EP, ["FIND", "CRAWL", "INDEX", "RANK"], ["find", "crawl", "index", "rank"],
            "MOSTLY DONE BEFORE YOU TYPE", "before")
write_close(EP, 26, "twenty-six")
configure_build(EP, CONFIG)
# re-runs replace this episode's CSS block instead of stacking copies of it
panel = EPS / EP / "src" / "panel.css"
s = panel.read_text(encoding="utf-8")
if "/* ep25 */" in s:
    panel.write_text(s[:s.index("/* ep25 */")].rstrip() + "\n", encoding="utf-8")
add_css(EP, CSS)
print("ep25 templates written")
