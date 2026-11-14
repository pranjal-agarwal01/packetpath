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
          // The money moves later. In clearing and settlement, the banks pay each other within a few days.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var b1 = CP.bank(svg, 230, 1150, "YOUR BANK", true);
          var b2 = CP.bank(svg, 850, 1150, "SHOP'S BANK", true);
          var coin = el("g", {}, svg);
          el("circle", { cx: 0, cy: 0, r: 30, class: "card-fg" }, coin);
          K.txt(coin, 0, 11, "₹", "lab-fg mid");
          K.travel(tl, coin, [330, 1130], [750, 1130], C.money - 0.1, 1.0);
          var steps = el("g", {}, svg);
          G.pill(steps, 360, 1360, "CLEARING", { align: "mid", size: 26, h: 46, outline: true });
          K.txt(steps, 540, 1369, "→", "lab-fg mid");
          G.pill(steps, 740, 1360, "SETTLEMENT", { align: "mid", size: 26, h: 46 });
          K.pop(tl, steps, C.clearing - 0.2);
          K.popIn(tl, G.pill(svg, 540, 1440, "WITHIN A FEW DAYS", { align: "mid", size: 26, h: 46, outline: true }), C.few - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
