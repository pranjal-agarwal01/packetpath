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
          // But every change ships everything, and you scale it all together.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var m = MS.mono(svg, 290, 1130, 340, 260);
          var hi = el("rect", { x: 136, y: 1096, width: 308, height: 68, rx: 14, class: "ln-fg", style: "fill:none" }, svg);
          K.reveal(tl, hi, C.change - 0.1, 0.2);
          K.reveal(tl, K.txt(svg, 290, 1310, "ONE UPDATE", "lab-fg mid sm"), C.change);
          K.pop(tl, G.pill(svg, 290, 1400, "SHIPS EVERYTHING", { align: "mid", size: 26, h: 48, outline: true }), C.everything - 0.12);
          var cp = el("g", {}, svg);
          [700, 810, 920].forEach(function (x) {
            el("rect", { x: x - 45, y: 1040, width: 90, height: 180, rx: 12, class: "card-fg" }, cp);
            [0, 1, 2].forEach(function (k) { el("rect", { x: x - 30, y: 1062 + k * 50, width: 60, height: 36, rx: 6, class: "card" }, cp); });
          });
          K.txt(cp, 810, 1310, "SCALE IT ALL", "lab-fg mid sm");
          K.pop(tl, cp, C.scale - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
