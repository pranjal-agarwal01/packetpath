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
          // Its regex could backtrack: on some inputs, it tried more and more ways to match.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var rule = K.sheet(svg, 190, 1000, 700, [{ t: ".*(?:.*=.*)", c: "k-code" }], { lh: 56 });
          K.txt(svg, 540, 1160, "BACKTRACKING (SIMPLIFIED)", "lab-fg mid");
          var tries = el("g", {}, svg);
          for (var i = 0; i < 6; i++) {
            var w = 60 + i * i * 22;
            var bar = el("path", { d: "M220 " + (1220 + i * 40) + "H" + (220 + Math.min(w, 660)), class: i < 5 ? "lt-bar" : "lt-bar-hot" }, tries);
            K.reveal(tl, bar, C.tried - 0.3 + i * 0.22, 0.15);
          }
          K.txt(svg, 900, 1478, "TRIES PER INPUT", "lab end sm");
          K.punch(tl, rule, C.backtrack - 0.05, 1.04);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
