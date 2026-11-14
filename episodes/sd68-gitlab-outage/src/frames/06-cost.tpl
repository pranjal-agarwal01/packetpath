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
          // GitLab was down about 18 hours, and lost those six hours of data, at least five thousand projects.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var a = el("g", {}, svg);
          K.txt(a, 540, 1100, "~18 HOURS", "k-big");
          K.txt(a, 540, 1160, "DOWN", "lab mid");
          K.pop(tl, a, C.down - 0.15);
          var b = el("g", {}, svg);
          K.txt(b, 540, 1290, "6 HOURS OF DATA LOST", "lab-fg mid");
          K.pop(tl, b, C.lost - 0.12);
          K.popIn(tl, G.pill(svg, 540, 1400, "5,000+ PROJECTS", { align: "mid", size: 32, h: 58 }), C.thousand - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
