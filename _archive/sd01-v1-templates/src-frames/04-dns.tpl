<!DOCTYPE html>
<html>
  <head><meta charset="UTF-8"></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .run { fill: #f2f2f0; }
      </style>
      <div id="root" data-composition-id="__ID__" data-width="1080" data-height="1920">
        <div id="__ID__-pw" class="pw"><svg id="__ID__-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg" /></div>
      </div>
      <script>
        /*__LIB__*/
        /*__CUES__*/
        (function () {
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });
          var lines = el("g", {}, svg);

          // nodes: iso wire boxes. top row = the DNS servers, bottom row = you and your resolver
          function node(x, y, label, labelY, size) {
            var s = size || 90, P = G.iso({ ox: x, oy: y, k: 1 });
            var B = G.box(P, [-s / 2, 0, -s / 2], [s, s * 0.85, s]);
            var g = el("g", {}, svg);
            G.wire(g, B);
            var h = el("g", { class: "hi", opacity: 0 }, svg);
            G.wire(h, B);
            var t = el("text", { x: x, y: labelY, class: "lab mid" }, svg);
            t.textContent = label;
            var ys = B.v.map(function (v) { return v[1]; }), top = Math.min.apply(null, ys), bot = Math.max.apply(null, ys);
            return { g: g, h: h, t: t, x: x, top: top, bot: bot, mid: (top + bot) / 2 };
          }
          var you = node(190, 1400, "YOU", 1500, 80);
          var res = node(450, 1400, "RESOLVER", 1500);
          var root = node(230, 1180, "ROOT", 1040);
          var com = node(540, 1180, ".COM", 1040);
          var ns = node(850, 1180, "GOOGLE NS", 1040);
          [you, res, root, com, ns].forEach(function (n, i) {
            tl.fromTo([n.g, n.t], { opacity: 0, y: 18 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, 0.15 + i * 0.07);
          });

          // a query travels: dashed path draws, a dot runs along it, the target lights
          function hop(a, b, at, cls, back) {
            var x1 = a.x, y1 = back ? a.top + 10 : a.mid, x2 = b.x, y2 = back ? b.bot - 6 : b.mid;
            if (!back && b.top < a.top) { y1 = a.top + 10; y2 = b.bot - 6; }
            var p = el("path", { d: "M" + x1 + " " + y1 + "L" + x2 + " " + y2, class: cls || "dash" }, lines);
            G.draw(tl, p, at, 0.4);
            var d = el("circle", { r: 7, class: "run", opacity: 0 }, svg);
            tl.fromTo(d, { attr: { cx: x1, cy: y1 }, opacity: 1 }, { attr: { cx: x2, cy: y2 }, duration: 0.4, ease: "power2.inOut", immediateRender: false }, at);
            tl.fromTo(d, { opacity: 1 }, { opacity: 0, duration: 0.15, immediateRender: false }, at + 0.4);
            tl.fromTo(b.h, { opacity: 0 }, { opacity: 1, duration: 0.2, immediateRender: false }, at + 0.35);
            return p;
          }
          hop(you, res, C.asks - 0.1);
          tl.fromTo(you.h, { opacity: 0 }, { opacity: 1, duration: 0.2 }, C.asks - 0.15);
          hop(res, root, C.dns);
          hop(res, com, C.phone);
          hop(res, ns, C.phone + 0.55);
          [root, com].forEach(function (n, i) {
            tl.fromTo(n.h, { opacity: 1 }, { opacity: 0, duration: 0.3, immediateRender: false }, C.ip - 0.2);
          });

          // the answer comes back as solid lines, then the card
          var back1 = el("path", { d: "M" + ns.x + " " + (ns.bot - 6) + "L" + res.x + " " + (res.top + 10), class: "ln-fg" }, lines);
          G.draw(tl, back1, C.ip - 0.25, 0.35);
          var back2 = el("path", { d: "M" + res.x + " " + res.mid + "L" + you.x + " " + you.mid, class: "ln-fg" }, lines);
          G.draw(tl, back2, C.ip + 0.1, 0.3);

          var card = el("g", {}, svg);
          el("text", { x: 616, y: 1322, class: "lab" }, card).textContent = "A RECORD · EXAMPLE";
          el("rect", { x: 604, y: 1342, width: 352, height: 116, rx: 12, class: "card-fg" }, card);
          el("text", { x: 628, y: 1388, class: "mono" }, card).textContent = "google.com";
          el("text", { x: 628, y: 1434, class: "mono-fg" }, card).textContent = "→ 142.250.80.46";
          tl.fromTo(card, { opacity: 0, x: 24 }, { opacity: 1, x: 0, duration: 0.45, ease: "power3.out" }, C.address - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
