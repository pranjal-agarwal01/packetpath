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
          // Three: a cache keeps popular answers close, so the second request is faster.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var br = K.browser(svg, 210, 1200, 220, 150, "YOU");
          var ca = K.card(svg, 540, 1200, 180, 110, "CACHE", { lit: true, size: 30 });
          var db = K.db(svg, 860, 1140, 80, 110, "DATABASE");
          var a1 = K.arrow(svg, [325, 1200], [445, 1200]);
          var a2 = K.arrow(svg, [635, 1200], [775, 1200], "ln");
          K.pop(tl, ca, C.cache - 0.15);
          K.drawArrow(tl, a1, C.popular - 0.2);
          K.pop(tl, K.txt(svg, 540, 1290, "POPULAR ANSWERS, CLOSE", "lab-fg mid sm"), C.close - 0.2);
          var row = el("g", {}, svg);
          K.txt(row, 330, 1420, "1ST REQUEST: SLOW", "lab mid");
          K.pop(tl, row, C.popular + 0.2);
          K.popIn(tl, G.pill(svg, 760, 1412, "2ND: FAST", { align: "mid", size: 30, h: 56 }), C.second - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
