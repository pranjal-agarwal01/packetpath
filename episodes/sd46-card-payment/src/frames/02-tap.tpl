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
          // You tap. The terminal sends the card details and the amount to the shop's bank, the acquirer.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var t = CP.terminal(svg, 250, 1200, "SHOP TERMINAL");
          var c = CP.card(svg, 250, 1060, 0.8);
          tl.fromTo(c, { y: -40, opacity: 0 }, { y: 0, opacity: 1, duration: 0.4, ease: "power2.out" }, K.at(C.tap - 0.25));
          var a = CP.bank(svg, 820, 1200, "ACQUIRER (SHOP'S BANK)", true);
          var req = el("g", {}, svg);
          K.card(req, 540, 1140, 290, 90, null, { lit: true });
          K.txt(req, 540, 1132, "CARD + AMOUNT", "lab-fg mid sm");
          K.txt(req, 540, 1162, "₹ 450", "lab mid sm");
          K.pop(tl, req, C.details - 0.2);
          var ar = K.arrow(svg, [320, 1230], [720, 1230]);
          K.drawArrow(tl, ar, C.sends - 0.1, 0.5);
          K.reveal(tl, a, C.acquirer - 0.3);
          K.txt(svg, 930, 1478, "SIMPLIFIED", "lab end sm");
          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
