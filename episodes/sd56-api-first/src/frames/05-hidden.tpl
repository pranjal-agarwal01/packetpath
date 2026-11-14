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
          // Now hidden questions surface: how do you page through results, and what if a like is sent twice?
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.txt(svg, 540, 1070, "HIDDEN QUESTIONS", "lab-fg mid");
          [[C.page, "HOW DO YOU PAGE?"], [C.like, "A LIKE SENT TWICE?"]].forEach(function (r, k) {
            var g = el("g", {}, svg), y = 1190 + k * 140;
            K.qmark(g, 240, y, 30);
            el("rect", { x: 300, y: y - 44, width: 560, height: 88, rx: 14, class: "card-fg" }, g);
            K.txt(g, 580, y + 11, r[1], "lab-fg mid");
            K.pop(tl, g, r[0] - 0.15);
          });
          K.reveal(tl, K.txt(svg, 540, 1460, "FOUND BEFORE ANY BOX", "lab mid"), C.twice + 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
