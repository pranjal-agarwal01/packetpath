<!doctype html>
<html>
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .batch { fill: #0b0b0b; stroke: #c9c9c7; stroke-width: 2.4; }
      </style>
      <div id="root" data-composition-id="__ID__" data-width="1080" data-height="1920">
        <div id="__ID__-pw" class="pw"><svg id="__ID__-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"></svg></div>
      </div>
      <script>
        /*__LIB__*/
        /*__SCENE__*/
        /*__CUES__*/
        (function () {
          // Behind the scenes the banks settle the totals with each other later, in batches.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), mov = el("g", {}, svg);
          UP.seg(lines, [370, 1256], [700, 1256], "dash");
          var a = UP.bank(top, 270, 1316, "YOUR BANK");
          var b = UP.bank(top, 810, 1316, "THEIR BANK");
          var stack = el("g", {}, mov);
          [2, 1, 0].forEach(function (k) {
            el("rect", { x: -44 + k * 7, y: -30 - k * 7, width: 88, height: 54, rx: 7, class: "batch" }, stack);
          });
          UP.txt(stack, 7, 2, "NET", "mono-fg", { size: 22, mid: true });
          tl.fromTo(stack, { x: 420, y: 1240, opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: true }, C.settle - 0.3);
          tl.fromTo(stack, { x: 420, y: 1240 }, { x: 660, y: 1240, duration: 1.2, ease: "power1.inOut", immediateRender: false }, C.totals - 0.1);
          var later = G.pill(svg, 540, 1440, "NET TOTALS, LATER, IN BATCHES", { align: "mid", size: 26 });
          UP.pop(tl, later, C.later - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
