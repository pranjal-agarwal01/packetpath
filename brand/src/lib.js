// Shared drawing helpers, inlined into every composition by tools/build.py.
// Wireframe boxes are projected once at build time (perspective or isometric) and drawn as
// SVG; motion then runs on plain transforms and opacity, so every frame is a pure function of
// the timeline position.
var G = (function () {
  var NS = "http://www.w3.org/2000/svg";

  function el(tag, attrs, parent) {
    var n = document.createElementNS(NS, tag);
    for (var k in attrs) n.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(n);
    return n;
  }

  // Perspective camera: yaw around Y, then pitch around X, then divide by depth.
  function persp(o) {
    var cy = Math.cos(o.yaw), sy = Math.sin(o.yaw), cp = Math.cos(o.pitch), sp = Math.sin(o.pitch);
    return function (p) {
      var x = p[0] * cy + p[2] * sy, z = -p[0] * sy + p[2] * cy, y = p[1];
      var y2 = y * cp - z * sp, z2 = y * sp + z * cp;
      var s = o.f / (o.dist - z2);
      return [o.cx + x * s, o.cy - y2 * s, -z2];
    };
  }

  // Three-quarter orthographic view (not true isometric, so a box's hidden corner never sits
  // behind its front corner). Sees the +x and +z faces and the top.
  function iso(o) {
    var yaw = o.yaw == null ? -0.6 : o.yaw, pitch = o.pitch == null ? 0.5 : o.pitch;
    var cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);
    return function (p) {
      var x = p[0] * cy + p[2] * sy, z = -p[0] * sy + p[2] * cy, y = p[1];
      var y2 = y * cp - z * sp, z2 = y * sp + z * cp;
      return [o.ox + x * o.k, o.oy - y2 * o.k, -z2];
    };
  }

  // Box from its min corner and size. Returns projected vertices, edges split into the three
  // hidden ones (meeting at the farthest vertex) and the rest, and the visible faces.
  function box(project, at, size) {
    var V = [];
    for (var i = 0; i < 2; i++) for (var j = 0; j < 2; j++) for (var k = 0; k < 2; k++)
      V.push(project([at[0] + i * size[0], at[1] + j * size[1], at[2] + k * size[2]]));
    var far = 0;
    for (var n = 1; n < 8; n++) if (V[n][2] > V[far][2]) far = n;
    var front = [], back = [];
    for (var a = 0; a < 8; a++) for (var b = a + 1; b < 8; b++) {
      var d = a ^ b;
      if (d !== 1 && d !== 2 && d !== 4) continue;
      (a === far || b === far ? back : front).push([V[a], V[b]]);
    }
    // Faces: each a fixed axis bit at 0 or 1. A face is visible when it does not touch the
    // farthest vertex and its centre is nearer than the box centre (true for a convex box
    // seen from outside, which all ours are).
    var faces = [];
    [[4, "x"], [2, "y"], [1, "z"]].forEach(function (ax) {
      [0, 1].forEach(function (side) {
        var idx = [];
        for (var q = 0; q < 8; q++) if (((q & ax[0]) ? 1 : 0) === side) idx.push(q);
        if (idx.indexOf(far) !== -1) return;
        // order the 4 corners around the face
        var o = idx.slice().sort(function (p, r) { return p - r; });
        var ring = [o[0], o[1], o[3], o[2]];
        faces.push({ axis: ax[1], side: side, pts: ring.map(function (q) { return V[q]; }) });
      });
    });
    return { v: V, front: front, back: back, faces: faces };
  }

  function seg(edges) {
    return edges.map(function (e) {
      return "M" + e[0][0].toFixed(1) + " " + e[0][1].toFixed(1) + "L" + e[1][0].toFixed(1) + " " + e[1][1].toFixed(1);
    }).join("");
  }

  function poly(pts) {
    return "M" + pts.map(function (p) { return p[0].toFixed(1) + " " + p[1].toFixed(1); }).join("L") + "Z";
  }

  // Draw a wireframe box into a group: hidden edges dim, visible edges bright.
  function wire(g, B, o) {
    o = o || {};
    el("path", { d: seg(B.back), class: "edge-back" }, g);
    if (o.fill) B.faces.forEach(function (f) {
      el("path", { d: poly(f.pts), class: "face face-" + f.axis }, g);
    });
    el("path", { d: seg(B.front), class: "edge" }, g);
    return g;
  }

  function solid(g, B) {
    B.faces.forEach(function (f) { el("path", { d: poly(f.pts), class: "solid solid-" + f.axis }, g); });
    el("path", { d: seg(B.front), class: "solid-edge" }, g);
    return g;
  }

  // Deterministic pseudo-random in [0, 1) from an integer.
  function rnd(i) {
    var x = Math.sin(i * 127.1 + 311.7) * 43758.5453;
    return x - Math.floor(x);
  }

  // Text pill. Geist Mono advances 0.6em per glyph, so widths are exact without measuring.
  function pill(parent, x, y, text, o) {
    o = o || {};
    var size = o.size || 28, track = o.track == null ? 0.04 : o.track;
    var w = text.length * size * (0.6 + track) + 2 * (o.pad || 16), h = o.h || 48;
    var x0 = o.align === "mid" ? x - w / 2 : o.align === "end" ? x - w : x;
    var g = el("g", {}, parent);
    el("rect", { x: x0, y: y - h / 2, width: w, height: h, rx: 7, class: o.outline ? "pill-o" : "pill" }, g);
    var t = el("text", { x: x0 + (o.pad || 16), y: y + size * 0.36, class: o.outline ? "pill-ot" : "pill-t" }, g);
    if (o.size) t.setAttribute("style", "font-size:" + size + "px");
    t.textContent = text;
    g.w = w;
    return g;
  }

  // Stroke draw-on for any path or line.
  function draw(tl, node, at, dur, ease) {
    var len = node.getTotalLength();
    tl.fromTo(node, { attr: { "stroke-dasharray": len + " " + len, "stroke-dashoffset": len } },
      { attr: { "stroke-dashoffset": 0 }, duration: dur || 0.5, ease: ease || "power2.inOut" }, at);
    return len;
  }

  // Panel seam: blur-crossfade in at the slot start, out over the overlap at the end.
  // Each panel enters its own way (kind: blur, right, up, pop) so the cut never feels mechanical.
  function seam(tl, wrap, cues, kind) {
    var from = { opacity: 0, filter: "blur(10px)" }, to = { opacity: 1, filter: "blur(0px)", duration: 0.32, ease: "power3.out" };
    if (kind === "right") { from.x = 90; to.x = 0; }
    if (kind === "up") { from.y = 70; to.y = 0; }
    if (kind === "pop") { from.scale = 0.9; to.scale = 1; to.ease = "back.out(1.6)"; to.duration = 0.4; }
    tl.fromTo(wrap, from, to, 0.02);
    var outTo = { opacity: 0, filter: "blur(10px)", duration: 0.18, ease: "power2.in", immediateRender: false };
    if (kind === "right") outTo.x = -70;
    if (!cues.last) tl.fromTo(wrap, { opacity: 1, filter: "blur(0px)" }, outTo, cues.out - 0.2);
  }

  // A small camera push on a spoken key word: in fast, settle slow. Times must be ascending.
  function punches(tl, node, times, origin) {
    times.forEach(function (t, i) {
      tl.fromTo(node, { scale: 1, transformOrigin: origin || "540px 1200px" },
        { scale: 1.045, duration: 0.14, ease: "power2.out", immediateRender: i === 0 }, t);
      tl.fromTo(node, { scale: 1.045, transformOrigin: origin || "540px 1200px" },
        { scale: 1, duration: 0.6, ease: "power2.inOut", immediateRender: false }, t + 0.14);
    });
  }

  // Speech bubble: filled (dark text on white) or outline, tail pointing toward the speaker.
  function bubble(parent, x, y, text, o) {
    o = o || {};
    var size = o.size || 30, w = text.length * size * 0.6 + 40, h = size + 30;
    var x0 = o.align === "end" ? x - w : o.align === "mid" ? x - w / 2 : x;
    var g = el("g", {}, parent);
    var tx = o.tail === "right" ? x0 + w - 34 : o.tail === "mid" ? x0 + w / 2 - 8 : x0 + 26;
    el("path", { d: "M" + tx + " " + (y + h / 2 - 2) + "l8 18l10 -18z", class: o.outline ? "pill-o" : "pill" }, g);
    el("rect", { x: x0, y: y - h / 2, width: w, height: h, rx: h / 2, class: o.outline ? "pill-o" : "pill" }, g);
    var t = el("text", { x: x0 + 20, y: y + size * 0.36, class: o.outline ? "pill-ot" : "pill-t" }, g);
    t.setAttribute("style", "font-size:" + size + "px");
    t.textContent = text;
    return g;
  }

  function arrowHead(parent, x, y, ang, cls) {
    var a = 16, s = 0.5;
    var d = "M" + (x - a * Math.cos(ang - s)).toFixed(1) + " " + (y - a * Math.sin(ang - s)).toFixed(1) +
      "L" + x.toFixed(1) + " " + y.toFixed(1) +
      "L" + (x - a * Math.cos(ang + s)).toFixed(1) + " " + (y - a * Math.sin(ang + s)).toFixed(1);
    return el("path", { d: d, class: cls || "ln-fg" }, parent);
  }

  return { el: el, persp: persp, iso: iso, box: box, wire: wire, solid: solid, seg: seg, poly: poly, rnd: rnd,
    pill: pill, draw: draw, seam: seam, arrowHead: arrowHead, punches: punches, bubble: bubble };
})();
