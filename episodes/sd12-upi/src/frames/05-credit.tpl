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
          // NPCI tells the receiver's bank to credit them; both of you get a confirmation.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          UP.seg(lines, [438, 1236], [680, 1236], "ln-dim");
          var hb = UP.hub(top, 360, 1236);
          var bk = UP.bank(top, 760, 1296, "THEIR BANK");
          UP.travel(tl, req, [438, 1236], [[[684, 1236], 0.5]], C.tells - 0.1);
          var cr = G.pill(svg, 760, 1092, "+ INR 500", { align: "mid", size: 30 });
          UP.pop(tl, cr, C.credit - 0.05);
          var row = el("g", {}, svg);
          [[380, "YOU"], [700, "FRIEND"]].forEach(function (p, k) {
            var g = el("g", {}, row);
            el("rect", { x: p[0] - 110, y: 1408, width: 220, height: 64, rx: 10, class: "card" }, g);
            UP.txt(g, p[0] + 24, 1450, p[1], "lab-fg", { mid: true });
            UP.tick(g, p[0] - 74, 1440);
            UP.pop(tl, g, C.confirmation - 0.25 + k * 0.12);
          });

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
