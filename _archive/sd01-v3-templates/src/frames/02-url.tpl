<!DOCTYPE html>
<html>
  <head><meta charset="UTF-8"></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .addr { fill: #0b0b0b; stroke: #8c8c8a; stroke-width: 2.4; }
        .url { font: 500 42px "Geist Mono", monospace; fill: #f2f2f0; }
        .caret { fill: #f2f2f0; }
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

          // address bar typing the URL
          var URL = "https://google.com/", CW = 42 * 0.6, X0 = 166, Y = 1062;
          el("rect", { x: 120, y: 1004, width: 840, height: 92, rx: 46, class: "addr" }, svg);
          var typed = el("text", { x: X0, y: Y + 14, class: "url" }, svg);
          var caret = el("rect", { x: X0, y: Y - 22, width: 4, height: 46, class: "caret" }, svg);
          var T = { n: 0 };
          function setT() {
            var n = Math.round(T.n);
            typed.textContent = URL.slice(0, n);
            caret.setAttribute("x", (X0 + n * CW + 3).toFixed(1));
          }
          setT();
          tl.fromTo(T, { n: 0 }, { n: URL.length, duration: 0.75, ease: "none", onUpdate: setT }, 0.3);
          tl.fromTo(caret, { opacity: 1 }, { opacity: 0, duration: 0.15, immediateRender: false }, C.reads - 0.05);

          // the URL splits into labelled parts
          var parts = [["scheme", 0, 5], ["host", 8, 18], ["path", 18, 19]];
          parts.forEach(function (p, k) {
            var a = X0 + p[1] * CW, b = X0 + p[2] * CW, mid = (a + b) / 2;
            var g = el("g", {}, svg);
            var u = el("path", { d: "M" + a.toFixed(1) + " 1116V1128H" + b.toFixed(1) + "V1116", class: "ln-fg" }, g);
            var lead = el("path", { d: "M" + mid.toFixed(1) + " 1128V1170", class: "dash" }, g);
            var lab = el("text", { x: mid.toFixed(1), y: 1206, class: "lab-fg mid" }, g);
            lab.textContent = p[0].toUpperCase();
            var t = C.reads + k * 0.16;
            G.draw(tl, u, t, 0.3);
            tl.fromTo(lead, { opacity: 0 }, { opacity: 1, duration: 0.2 }, t + 0.15);
            tl.fromTo(lab, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, t + 0.2);
          });

          // DNS cache lookup: a box, a query, a miss
          var P = G.iso({ ox: 250, oy: 1395, k: 1 });
          var cache = el("g", {}, svg);
          G.wire(cache, G.box(P, [-70, 0, -70], [140, 100, 140]));
          var clab = el("text", { x: 250, y: 1478, class: "lab mid" }, cache);
          clab.textContent = "BROWSER MEMORY";
          tl.fromTo(cache, { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, C.memory - 0.15);

          var q = el("text", { x: 450, y: 1330, class: "mono" }, svg);
          q.textContent = "been to google.com?";
          var arrow = el("path", { d: "M410 1320H436", class: "ln" }, svg);
          tl.fromTo([q, arrow], { opacity: 0, x: -16 }, { opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }, C.recently - 0.1);
          var ans = el("text", { x: 450, y: 1398, class: "mono-fg" }, svg);
          ans.textContent = "→ not this time";
          var miss = G.pill(svg, 772, 1388, "MISS", { outline: true });
          tl.fromTo(ans, { opacity: 0 }, { opacity: 1, duration: 0.3 }, C.address - 0.1);
          tl.fromTo(miss, { opacity: 0, scale: 0.6, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.8)" }, C.address + 0.1);

          G.punches(tl, svg, [C.url, C.memory]);
          G.seam(tl, document.getElementById("__ID__-pw"), C, "right");
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
