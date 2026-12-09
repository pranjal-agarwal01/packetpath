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
          // Atomic: both happen, or neither does. A crash rolls it back.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          [[C.both, "BOTH STEPS HAPPEN", true], [C.neither, "NEITHER HAPPENS", true]].forEach(function (r, k) {
            var g = el("g", {}, svg), y = 1090 + k * 120;
            el("rect", { x: 160, y: y - 46, width: 760, height: 92, rx: 14, class: "card-fg" }, g);
            K.txt(g, 200, y + 10, r[1], "lab-fg");
            K.check(g, 860, y, 22);
            K.pop(tl, g, r[0] - 0.15);
          });
          var half = el("g", {}, svg);
          K.txt(half, 200, 1340, "HALF DONE", "lab");
          K.cross(half, 860, 1330, 22);
          K.pop(tl, half, C.neither + 0.3);
          K.popIn(tl, G.pill(svg, 540, 1450, "CRASH → ROLL BACK", { align: "mid", size: 30, h: 54 }), C.rolls - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
