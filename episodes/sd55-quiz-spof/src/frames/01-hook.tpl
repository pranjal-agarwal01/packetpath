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
          // Hook (and the cover): quiz, five designs, one weak spot each.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var cards = el("g", {}, svg);
          [[260, 1110], [540, 1110], [820, 1110], [400, 1290], [680, 1290]].forEach(function (p, i) {
            K.card(cards, p[0], p[1], 200, 130, null, { lit: true });
            K.txt(cards, p[0] - 60, p[1] - 30, "0" + (i + 1), "lab mid sm");
            K.qmark(cards, p[0], p[1] + 6, 26);
          });
          var q = G.pill(svg, 540, 1450, "FIND THE SINGLE POINT OF FAILURE", { align: "mid", size: 26, h: 50 });
          K.punch(tl, cards, C.five - 0.05, 1.04);
          K.punch(tl, q, C.single - 0.05, 1.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
