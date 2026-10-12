<!doctype html>
<html>
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .link { stroke: #f2f2f0; stroke-width: 4; stroke-linecap: round; fill: none; }
      </style>
      <div id="root" data-composition-id="__ID__" data-width="1080" data-height="1920">
        <div id="__ID__-pw" class="pw"><svg id="__ID__-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"></svg></div>
      </div>
      <script>
        /*__LIB__*/
        /*__CUES__*/
        (function () {
          // One picture: the request travels down the locked line to the server.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          function machine(x, label) {
            var P = G.iso({ ox: x, oy: 1220, k: 1 });
            var g = el("g", {}, svg);
            G.wire(g, G.box(P, [-50, 0, -50], [100, 92, 100]));
            el("text", { x: x, y: 1306, class: "lab-fg mid" }, g).textContent = label;
            return g;
          }
          machine(230, "BROWSER");
          machine(850, "SERVER");
          el("path", { d: "M318 1176H762", class: "link" }, svg);
          el("path", { d: "M318 1192H762", class: "link" }, svg);

          var req = G.pill(svg, 330, 1086, "GET /home", { size: 34, h: 58 });
          tl.fromTo(req, { opacity: 0, x: 0 }, { opacity: 1, x: 0, duration: 0.35 }, C.asks - 0.1);
          tl.fromTo(req, { x: 0 }, { x: 200, duration: 1.0, ease: "power2.inOut", immediateRender: false }, C.asks + 0.35);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
