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
          // Know your sizes. A character is one byte, a 32-bit int is four, a 64-bit number is eight.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var rows = [["'A'", "CHARACTER", 1, "char"], ["42", "32-BIT INT", 4, "int"], ["1731600000", "64-BIT NUMBER", 8, "number"]];
          rows.forEach(function (r, i) {
            var y = 1080 + i * 150, g = el("g", {}, svg);
            K.txt(g, 150, y + 12, r[1], "lab-fg");
            for (var k = 0; k < r[2]; k++) el("rect", { x: 470 + k * 46, y: y - 20, width: 40, height: 40, rx: 6, class: "card-fg" }, g);
            K.txt(g, 470 + r[2] * 46 + 14, y + 10, r[2] + (r[2] > 1 ? " BYTES" : " BYTE"), "lab sm");
            K.pop(tl, g, C[r[3]] - 0.2);
          });
          K.pop(tl, G.pill(svg, 540, 1480, "ONE SQUARE = ONE BYTE", { align: "mid", size: 24, h: 44, outline: true }), C.sizes - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
