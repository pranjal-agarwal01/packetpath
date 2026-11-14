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
          // Hook (and the cover): don't guess storage for a million photos; use the method.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var tiles = el("g", {}, svg);
          for (var r = 0; r < 2; r++) for (var c = 0; c < 5; c++) PS.photo(tiles, 220 + c * 160, 1070 + r * 110, 0.9);
          K.txt(svg, 540, 1290, "× 1,000,000", "k-num");
          var q = K.qmark(svg, 540, 1380, 28);
          var m = G.pill(svg, 540, 1460, "A 30-SECOND METHOD", { align: "mid", size: 28, h: 50 });
          K.punch(tl, q, C.guess - 0.05, 1.15);
          K.punch(tl, m, C.method - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
