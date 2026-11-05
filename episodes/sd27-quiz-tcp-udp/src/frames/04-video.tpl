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
          // Three: a video call. A frame that shows up late is useless. Usually UDP.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.card(svg, 540, 1110, 400, 210, null, { lit: true });
          K.person(svg, 540, 1112, 1.05);
          K.txt(svg, 540, 1258, "VIDEO CALL", "lab-fg mid");
          var row = el("g", {}, svg), late = QT.tile(row, 690, 1326, 3, true);
          [1, 2, 4].forEach(function (n, k) { QT.tile(row, [390, 540, 840][k], 1326, n, false); });
          K.pop(tl, row, C.frame - 0.12);
          var lab = K.txt(svg, 690, 1392, "LATE", "lab-fg mid sm");
          K.reveal(tl, lab, C.late - 0.1);
          var x = K.cross(svg, 740, 1292, 18);
          K.popIn(tl, x, C.useless - 0.1);
          K.popIn(tl, QT.answer(svg, "USUALLY UDP"), C.udp - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
