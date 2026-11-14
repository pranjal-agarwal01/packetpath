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
          // The acquirer passes the request to the card network, like Visa, Mastercard or RuPay.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var a = CP.bank(svg, 240, 1170, "ACQUIRER", true);
          var h = CP.hub(svg, 780, 1170, "CARD NETWORK", true);
          var ar = K.arrow(svg, [340, 1170], [680, 1170]);
          K.drawArrow(tl, ar, C.passes - 0.1, 0.5);
          K.reveal(tl, h, C.network - 0.3);
          var names = el("g", {}, svg);
          [["VISA", 290], ["MASTERCARD", 540], ["RUPAY", 790]].forEach(function (n) {
            G.pill(names, n[1], 1400, n[0], { align: "mid", size: 26, h: 46, outline: true });
          });
          K.pop(tl, names, C.visa - 0.2);
          K.txt(svg, 930, 1478, "SIMPLIFIED", "lab end sm");
          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
