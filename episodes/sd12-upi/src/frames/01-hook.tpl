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
          // Hook (and the cover): your phone, and the two banks that actually hold the money.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg);
          UP.seg(lines, [262, 1250], [480, 1250], "dash");
          UP.seg(lines, [640, 1250], [770, 1250], "dash");
          UP.phone(top, 190, 1250, "YOU");
          UP.bank(top, 560, 1310, "YOUR BANK", true);
          UP.bank(top, 850, 1310, "THEIR BANK", true);
          G.pill(svg, 970, 925, "SIMPLIFIED", { align: "end", size: 22, outline: true, h: 40 });
          var never = G.pill(svg, 540, 1450, "THE APP NEVER HOLDS IT", { align: "mid", size: 28 });
          var money = G.pill(svg, 705, 1092, "THE MONEY IS HERE", { align: "mid", size: 24, outline: true, h: 42 });
          UP.pulse(tl, never, C.never - 0.05, 1.08);
          UP.pulse(tl, money, C.does - 0.1, 1.08);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
