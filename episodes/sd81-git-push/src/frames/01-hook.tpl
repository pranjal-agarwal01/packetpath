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
          // Hook (and the cover): you type git push, and your work is on GitHub; five things just happened.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var cmd = K.sheet(svg, 290, 1000, 500, [{ t: "$ git push", c: "k-code" }], { lh: 52 });
          K.laptop(svg, 230, 1250, "YOUR LAPTOP");
          K.cloud(svg, 850, 1240, "GITHUB", 0.9);
          K.arrow(svg, [360, 1250], [720, 1250], "ln-fg");
          var p = G.pill(svg, 540, 1450, "5 THINGS JUST HAPPENED", { align: "mid", size: 30, h: 56 });
          K.punch(tl, cmd, C.push - 0.05, 1.06);
          K.punch(tl, p, C.five - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
