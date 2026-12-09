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
          // Far more room, and one can fail safely, but servers should be stateless.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var srv = VH.three(svg, 540, 1140, 90, 250);
          K.reveal(tl, K.txt(svg, 540, 1030, "ADD MORE ANY TIME", "lab-fg mid"), C.room - 0.15);
          var x = K.cross(svg, 290, 1120, 26);
          K.fade(tl, srv.s[0], C.fail - 0.15, 1, 0.3, 0.3);
          K.popIn(tl, x, C.fail - 0.1);
          K.reveal(tl, K.txt(svg, 540, 1330, "ONE FAILS, THE OTHERS SERVE", "lab mid sm"), C.safely - 0.1);
          K.popIn(tl, G.pill(svg, 540, 1440, "KEEP SERVERS STATELESS", { align: "mid", size: 30, h: 54 }), C.stateless - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
