<!doctype html>
<html>
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
      </style>
      <div id="root" data-composition-id="__ID__" data-width="1080" data-height="1920">
        <div id="__ID__-pw" class="pw"><svg id="__ID__-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"></svg></div>
      </div>
      <script>
        /*__LIB__*/
        /*__SCENE__*/
        /*__CUES__*/
        (function () {
          // Two: a load balancer spreads requests across many servers, so no single one drowns.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lb = K.card(svg, 400, 1230, 200, 90, "BALANCER", { lit: true, size: 26 });
          var ins = el("g", {}, svg);
          [1150, 1230, 1310].forEach(function (y) { K.arrow(ins, [140, y], [295, 1230]); });
          K.txt(ins, 170, 1400, "REQUESTS", "lab-fg mid sm");
          var outs = el("g", {}, svg), srv = el("g", {}, svg);
          [1080, 1230, 1380].forEach(function (y) {
            K.arrow(outs, [505, 1230], [700, y]);
            K.server(srv, 800, y - 40, 70);
          });
          K.pop(tl, lb, C.load - 0.15);
          K.pop(tl, ins, C.requests - 0.2);
          K.pop(tl, srv, C.many - 0.2);
          K.reveal(tl, outs, C.spreads - 0.1, 0.4);
          K.pop(tl, G.pill(svg, 540, 1500, "NO SINGLE SERVER DROWNS", { align: "mid", size: 26, h: 46, outline: true }), C.single - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
