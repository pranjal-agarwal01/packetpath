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
          // Five: UIDAI's central database checks it and sends back a digitally signed yes or no.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var db = K.db(svg, 260, 1080, 100, 110, "CENTRAL DATABASE", true);
          K.pop(tl, db, C.central - 0.15);
          var ok = K.check(svg, 260, 1320, 24);
          K.popIn(tl, ok, C.checks - 0.05);
          var a = K.arrow(svg, [420, 1160], [600, 1160]);
          K.drawArrow(tl, a, C.sends - 0.1, 0.4);
          var ans = el("g", {}, svg);
          K.card(ans, 790, 1160, 340, 150, null, { lit: true });
          K.txt(ans, 790, 1150, "YES / NO", "k-num");
          K.txt(ans, 790, 1205, "DIGITALLY SIGNED", "lab mid sm");
          K.pop(tl, ans, C.signed - 0.2);
          K.pop(tl, K.txt(svg, 790, 1290, "BACK TO THE APP", "lab-fg mid sm"), C.yes - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
