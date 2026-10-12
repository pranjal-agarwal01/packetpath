<!doctype html>
<html>
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .addr { fill: #0b0b0b; stroke: #8c8c8a; stroke-width: 2.6; }
        .url { font: 500 56px "Geist Mono", monospace; fill: #f2f2f0; }
        .caret { fill: #f2f2f0; }
      </style>
      <div id="root" data-composition-id="__ID__" data-width="1080" data-height="1920">
        <div id="__ID__-pw" class="pw"><svg id="__ID__-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"></svg></div>
      </div>
      <script>
        /*__LIB__*/
        /*__CUES__*/
        (function () {
          // One picture: the address you typed, and the browser's memory being checked for it.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var URL = "google.com", CW = 56 * 0.6, X0 = 540 - URL.length * CW / 2, Y = 1052;
          el("rect", { x: 200, y: 990, width: 680, height: 116, rx: 58, class: "addr" }, svg);
          var typed = el("text", { x: X0, y: Y + 20, class: "url" }, svg);
          var caret = el("rect", { x: X0, y: Y - 26, width: 5, height: 56, class: "caret" }, svg);
          var T = { n: 0 };
          function setT() {
            var n = Math.round(T.n);
            typed.textContent = URL.slice(0, n);
            caret.setAttribute("x", (X0 + n * CW + 4).toFixed(1));
          }
          setT();
          tl.fromTo(T, { n: 0 }, { n: URL.length, duration: 0.6, ease: "none", onUpdate: setT }, 0.25);
          tl.fromTo(caret, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, C.checks - 0.2);

          // the browser's memory
          var P = G.iso({ ox: 540, oy: 1380, k: 1 });
          var mem = el("g", {}, svg);
          G.wire(mem, G.box(P, [-80, 0, -80], [160, 120, 160]));
          el("text", { x: 540, y: 1488, class: "lab mid" }, mem).textContent = "BROWSER MEMORY";
          var link = el("path", { d: "M540 1112V1226", class: "dash" }, svg);
          tl.fromTo(mem, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.5, ease: "power2.out" }, C.checks - 0.25);
          G.draw(tl, link, C.checks + 0.2, 0.45);

          // the answer: not in memory this time
          var miss = G.pill(svg, 540, 1290, "NOT HERE", { align: "mid", outline: true, size: 30 });
          tl.fromTo(miss, { opacity: 0, scale: 0.85, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.4, ease: "power2.out" }, C.address);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
