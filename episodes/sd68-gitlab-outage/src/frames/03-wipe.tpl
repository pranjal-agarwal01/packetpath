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
          // To reset the replica, an engineer wiped its data folder, but on the primary. About 300 gigabytes, gone.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var g = GL.pair(svg, 1030);
          var meant = K.arrow(svg, [780, 1305], [780, 1248], "ln");
          K.reveal(tl, meant, C.reset - 0.1);
          K.reveal(tl, K.txt(svg, 780, 1340, "MEANT: WIPE THIS ONE", "lab mid sm"), C.reset);
          var hit = K.arrow(svg, [300, 1305], [300, 1248]);
          K.drawArrow(tl, hit, C.primary - 0.2, 0.3);
          K.reveal(tl, K.txt(svg, 300, 1340, "RAN HERE", "lab-fg mid sm"), C.primary);
          K.fade(tl, g.p, C.primary + 0.2, 1, 0.25, 0.5);
          K.popIn(tl, G.pill(svg, 540, 1440, "ABOUT 300 GB, GONE", { align: "mid", size: 32, h: 58 }), C.gigabytes - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
