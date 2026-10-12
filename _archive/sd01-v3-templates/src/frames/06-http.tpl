<!DOCTYPE html>
<html>
  <head><meta charset="UTF-8"></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .req { font: 500 38px "Geist Mono", monospace; fill: #f2f2f0; }
        .req-dim { font: 400 38px "Geist Mono", monospace; fill: #8c8c8a; }
        .caret { fill: #f2f2f0; }
        .link { stroke: #f2f2f0; stroke-width: 4; stroke-linecap: round; fill: none; }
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

          // request card types itself
          var card = el("g", {}, svg);
          el("rect", { x: 130, y: 990, width: 820, height: 246, rx: 14, class: "card" }, card);
          el("text", { x: 160, y: 1038, class: "lab" }, card).textContent = "HTTP REQUEST";
          el("path", { d: "M160 1058H920", class: "ln-dim" }, card);
          var rows = [["GET", " / HTTP/1.1"], ["Host:", " google.com"], ["Accept:", " text/html"]];
          var CW = 38 * 0.6, texts = [];
          rows.forEach(function (r, i) {
            var t = el("text", { x: 160, y: 1112 + i * 50 }, card);
            var a = el("tspan", { class: "req" }, t), b = el("tspan", { class: i === 0 ? "req" : "req-dim" }, t);
            texts.push({ a: a, b: b, r: r });
          });
          var caret = el("rect", { x: 160, y: 1082, width: 4, height: 40, class: "caret" }, card);
          var all = rows.map(function (r) { return r[0] + r[1]; });
          var total = all.reduce(function (s, x) { return s + x.length; }, 0);
          var T = { n: 0 };
          function setT() {
            var n = Math.round(T.n), row = 0, col = 0;
            texts.forEach(function (o, i) {
              var len = all[i].length, k = Math.max(0, Math.min(len, n));
              o.a.textContent = o.r[0].slice(0, k);
              o.b.textContent = k > o.r[0].length ? o.r[1].slice(0, k - o.r[0].length) : "";
              if (n > 0) { row = i; col = k; }
              n -= len;
            });
            caret.setAttribute("x", (160 + col * CW + 3).toFixed(1));
            caret.setAttribute("y", (1082 + row * 50).toFixed(1));
          }
          setT();
          tl.fromTo(card, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, 0.1);
          tl.fromTo(T, { n: 0 }, { n: total, duration: Math.max(0.9, C.get - C.asks + 0.6), ease: "none", onUpdate: setT }, C.asks - 0.1);

          // the line to the server, still encrypted
          function small(x, label) {
            var P = G.iso({ ox: x, oy: 1420, k: 1 });
            var g = el("g", {}, svg);
            G.wire(g, G.box(P, [-36, 0, -36], [72, 66, 72]));
            el("text", { x: x, y: 1500, class: "lab mid" }, g).textContent = label;
            return g;
          }
          small(210, "BROWSER");
          small(870, "SERVER");
          el("path", { d: "M282 1394H798", class: "link" }, svg);
          el("path", { d: "M282 1408H798", class: "link" }, svg);
          var enc = el("text", { x: 540, y: 1372, class: "lab mid" }, svg);
          enc.textContent = "ENCRYPTED";

          // on "home page": the request rides the line to the server
          var pkt = G.pill(svg, 300, 1401, "GET /", { align: "mid" });
          tl.fromTo(pkt, { opacity: 0, x: 0 }, { opacity: 1, x: 0, duration: 0.2 }, C.home - 0.25);
          tl.fromTo(pkt, { x: 0 }, { x: 470, duration: 0.7, ease: "power2.inOut", immediateRender: false }, C.home - 0.05);
          tl.fromTo(caret, { opacity: 1 }, { opacity: 0, duration: 0.15, immediateRender: false }, C.home - 0.25);

          G.punches(tl, svg, [C.get]);
          G.seam(tl, document.getElementById("__ID__-pw"), C, "up");
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
