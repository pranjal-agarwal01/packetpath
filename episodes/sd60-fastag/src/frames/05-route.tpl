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
          // NPCI's switch then routes the debit to whichever bank issued your tag.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg);
          FT.bank(top, 170, 1170, "ACQUIRER");
          var sw = K.card(top, 500, 1170, 220, 110, "NPCI SWITCH", { lit: true, size: 24 });
          K.pop(tl, sw, C.switch - 0.15);
          K.drawArrow(tl, K.arrow(lines, [250, 1170], [385, 1170]), C.switch - 0.1, 0.3);
          var iss = [1040, 1200, 1360].map(function (y, k) { return FT.bank(top, 800, y - 30, null, k == 1); });
          K.txt(top, 880, 1185, "ISSUER", "lab-fg sm");
          var hit = K.arrow(lines, [615, 1170], [715, 1170]);
          K.drawArrow(tl, hit, C.routes - 0.1, 0.4);
          [0, 2].forEach(function (k) { K.fade(tl, iss[k], C.issued - 0.1, 1, 0.3, 0.4); });

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
