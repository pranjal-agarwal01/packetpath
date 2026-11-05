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
          // One: sending an email. Every word has to arrive, in order. TCP.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.envelope(svg, 540, 1110, 230, true);
          K.txt(svg, 540, 1245, "SENDING AN EMAIL", "lab-fg mid");
          [C.every, C.arrive, C.order].forEach(function (t, k) {
            var w = G.pill(svg, 370 + k * 170, 1335, "WORD " + (k + 1), { align: "mid", size: 24, h: 44, outline: true });
            K.pop(tl, w, t - 0.12);
          });
          K.popIn(tl, QT.answer(svg, "TCP"), C.tcp - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
