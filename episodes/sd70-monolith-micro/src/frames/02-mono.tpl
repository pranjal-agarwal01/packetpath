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
          // A monolith is one codebase, one deploy. Simple to build and debug.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var m = MS.mono(svg, 540, 1130, 480, 290, "ONE CODEBASE");
          K.pop(tl, m, C.monolith - 0.15);
          var d = el("g", {}, svg);
          K.arrow(d, [540, 1290], [540, 1340], "ln-fg");
          K.txt(d, 540, 1385, "ONE DEPLOY", "lab-fg mid");
          K.pop(tl, d, C.deploy - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1460, "SIMPLE TO DEBUG", { align: "mid", size: 28, h: 52 }), C.simple - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
