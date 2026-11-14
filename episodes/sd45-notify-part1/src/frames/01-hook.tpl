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
          // Hook (and the cover): don't build three notification systems; build one.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var three = el("g", {}, svg);
          [["PUSH", 240], ["SMS", 540], ["EMAIL", 840]].forEach(function (r) {
            K.card(three, r[1], 1080, 230, 90, r[0] + " SYSTEM", { dash: true, size: 24 });
            K.cross(three, r[1] + 105, 1040, 20);
          });
          var one = el("g", {}, svg);
          K.card(one, 540, 1300, 560, 110, "ONE NOTIFICATION API", { lit: true, size: 32 });
          K.txt(one, 540, 1410, "PUSH · SMS · EMAIL", "lab-fg mid");
          K.punch(tl, three, C.three - 0.05, 1.04);
          K.punch(tl, one, C.one - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
