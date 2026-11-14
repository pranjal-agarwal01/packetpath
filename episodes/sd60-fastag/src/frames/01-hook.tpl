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
          // Hook (and the cover): no cash, no card, no stopping to pay; how FASTag pays the toll.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var gt = FT.gantry(svg, 230, 850, 1020);
          var c = FT.car(svg, 540, 1240, 1.2);
          K.txt(svg, 540, 1000, "TOLL LANE", "lab mid sm");
          var p = G.pill(svg, 540, 1390, "NO CASH · NO CARD", { align: "mid", size: 30, h: 54 });
          K.txt(svg, 540, 1462, "FASTAG · NETC (SIMPLIFIED)", "lab mid");
          K.punch(tl, p, C.cash - 0.05, 1.06);
          K.punch(tl, c.tag, C.fastag - 0.05, 1.6);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
