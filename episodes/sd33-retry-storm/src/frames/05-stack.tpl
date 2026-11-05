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
          // Stack it: three layers that each try three times turn one request into twenty-seven.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var xs = [175, 405, 635, 865], names = ["LAYER 1", "LAYER 2", "LAYER 3", "DATABASE"], ns = ["1", "3", "9", "27"];
          var cards = xs.map(function (x, k) {
            var g = el("g", {}, svg);
            K.card(g, x, 1190, 160, 150, null, { lit: k === 3 });
            K.txt(g, x, 1150, names[k], "lab mid sm");
            return g;
          });
          var nums = xs.map(function (x, k) { return K.txt(svg, x, 1235, ns[k], "k-num"); });
          [0, 1, 2].forEach(function (k) {
            K.arrow(svg, [xs[k] + 86, 1190], [xs[k + 1] - 86, 1190]);
            K.txt(svg, (xs[k] + xs[k + 1]) / 2, 1160, "×3", "lab-fg mid sm");
          });
          K.reveal(tl, nums[0], C.three - 0.15);
          K.reveal(tl, nums[1], C.each - 0.1);
          K.reveal(tl, nums[2], C.times - 0.1);
          K.popIn(tl, nums[3], C.twentyseven - 0.15);
          K.pop(tl, G.pill(svg, 540, 1420, "1 REQUEST → 27 CALLS AT THE BOTTOM", { align: "mid", size: 26, h: 46, outline: true }), C.twentyseven + 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
