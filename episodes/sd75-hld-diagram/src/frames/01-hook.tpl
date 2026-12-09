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
          // Hook (and the cover): ten minutes into a design interview you need one diagram; draw these five boxes first.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var d = el("g", {}, svg);
          HD.upto(d, 5);
          K.txt(svg, 100, 1385, "10 MINUTES IN", "lab-fg");
          var p = G.pill(svg, 540, 1450, "DRAW THESE 5 BOXES FIRST", { align: "mid", size: 30, h: 54 });
          K.punch(tl, d, C.diagram - 0.05, 1.03);
          K.punch(tl, p, C.five - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
