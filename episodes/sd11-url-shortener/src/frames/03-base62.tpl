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
          // The code is a counter written in base 62: digits, lowercase, uppercase.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg);
          var ctr = US.card(top, 540, 1066, 600, 76, "COUNTER  " + US.COUNTER, { size: 28, cls: "card" });
          var strip = el("g", {}, top);
          var lab = US.txt(strip, 540, 1184, "BASE 62 = 10 + 26 + 26", "lab-fg", { mid: true });
          var cells = [["0-9", C.digits], ["a-z", C.lowercase], ["A-Z", C.uppercase]].map(function (c, k) {
            var g = US.card(strip, 300 + k * 240, 1262, 200, 84, c[0], { size: 38, cls: "card" });
            US.pop(tl, g, c[1] - 0.15);
            return g;
          });
          var res = US.card(top, 540, 1430, 380, 88, "= " + US.CODE, { size: 44 });
          US.pop(tl, ctr, C.counter - 0.3);
          US.pop(tl, lab, C.b62 - 0.2);
          US.pop(tl, res, C.letters - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
