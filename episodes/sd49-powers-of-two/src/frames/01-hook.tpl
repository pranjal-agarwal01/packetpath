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
          // Hook (and the cover): never do byte math the slow way; learn four jumps.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var slow = el("g", {}, svg);
          K.txt(slow, 540, 1060, "1,048,576 × 1,024 = ?", "k-code-d mid");
          K.strike(tl, slow, 300, 780, 1050, 0.02);
          var ladder = el("g", {}, svg);
          [[10, "KB", "THOUSAND"], [20, "MB", "MILLION"], [30, "GB", "BILLION"], [40, "TB", "TRILLION"]].forEach(function (r, i) {
            var g = el("g", {}, ladder);
            K.card(g, 180 + i * 240, 1260, 200, 150, null, { lit: true });
            K.txt(g, 165 + i * 240, 1275, "2", "k-num");
            K.txt(g, 205 + i * 240, 1235, String(r[0]), "lab-fg mid");
            K.txt(g, 180 + i * 240, 1385, r[1], "lab-fg mid");
          });
          K.txt(svg, 540, 1470, "FOUR JUMPS", "lab-fg mid");
          K.punch(tl, slow, C.slow - 0.05, 1.04);
          K.punch(tl, ladder, C.four - 0.05, 1.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
