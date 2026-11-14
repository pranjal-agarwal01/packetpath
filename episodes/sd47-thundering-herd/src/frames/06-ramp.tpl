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
          // Fix two: let traffic back in slowly, a small share at a time, while the server warms up.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.txt(svg, 540, 1060, "SHARE OF TRAFFIC LET IN", "lab-fg mid");
          var steps = [[C.slowly, 0.25], [C.small, 0.5], [C.time, 0.75], [C.warms, 1.0]];
          steps.forEach(function (s, i) {
            var h = 300 * s[1], x = 230 + i * 170;
            var b = el("rect", { x: x, y: 1400 - h, width: 120, height: h, rx: 8, class: i == 3 ? "card-fg" : "card" }, svg);
            K.pop(tl, b, s[0] - 0.15);
          });
          el("path", { d: "M190 1400H890", class: "ln" }, svg);
          K.pop(tl, G.pill(svg, 540, 1455, "WHILE IT WARMS UP", { align: "mid", size: 26, h: 46, outline: true }), C.warms);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
