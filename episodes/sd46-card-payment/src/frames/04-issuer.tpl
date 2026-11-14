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
          // The network routes it to the issuer, your bank. It checks the card, your balance and fraud signals.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var h = CP.hub(svg, 220, 1130, "NETWORK", true);
          var b = CP.bank(svg, 760, 1130, "ISSUER (YOUR BANK)", true);
          var ar = K.arrow(svg, [300, 1130], [670, 1130]);
          K.drawArrow(tl, ar, C.routes - 0.1, 0.45);
          K.reveal(tl, b, C.issuer - 0.3);
          [["CARD", C.card], ["BALANCE", C.balance], ["FRAUD SIGNALS", C.fraud]].forEach(function (r, i) {
            var g = el("g", {}, svg), y = 1320 + i * 60;
            K.check(g, 340, y - 10, 18);
            K.txt(g, 380, y, r[0], "lab-fg");
            K.pop(tl, g, r[1] - 0.15);
          });

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
