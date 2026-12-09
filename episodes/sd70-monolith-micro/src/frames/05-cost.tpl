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
          // The cost: network calls that fail, and far more to run.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var sv = el("g", {}, svg);
          MS.FEATS.forEach(function (f, i) { K.card(sv, 200 + i * 340, 1080, 220, 90, f, { lit: true, size: 26 }); });
          var a1 = K.arrow(svg, [312, 1080], [428, 1080]);
          var a2 = K.arrow(svg, [652, 1080], [768, 1080]);
          K.drawArrow(tl, a1, C.network - 0.1, 0.3);
          K.drawArrow(tl, a2, C.calls - 0.05, 0.3);
          var x = K.cross(svg, 710, 1030, 22);
          K.popIn(tl, x, C.fail - 0.1);
          K.reveal(tl, K.txt(svg, 710, 1180, "CALLS FAIL", "lab-fg mid sm"), C.fail);
          K.pop(tl, G.pill(svg, 540, 1380, "FAR MORE TO RUN", { align: "mid", size: 30, h: 54, outline: true }), C.run - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
