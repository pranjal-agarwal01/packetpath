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
          // Four: typing commands on a server over SSH. Every keystroke counts. TCP.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var term = K.sheet(svg, 200, 1030, 680, [{ t: "$ ssh you@server" }, { t: "$ ls -la_", c: "k-code-d" }]);
          K.punch(tl, term, C.ssh - 0.05, 1.03);
          var keys = el("g", {}, svg);
          ["L", "S", "-", "L", "A"].forEach(function (c, k) {
            var g = el("g", {}, keys), x = 300 + k * 120;
            el("rect", { x: x - 36, y: 1270, width: 72, height: 66, rx: 10, class: "card-fg" }, g);
            K.txt(g, x, 1314, c, "mono-fg mid");
            K.pop(tl, g, C.keystroke - 0.25 + k * 0.07);
          });
          K.reveal(tl, K.txt(svg, 540, 1380, "EVERY KEY COUNTS", "lab mid sm"), C.counts - 0.1);
          K.popIn(tl, QT.answer(svg, "TCP"), C.tcp - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
