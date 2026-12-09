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
          // The first box over its limit is the bottleneck. Often the database.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var ch = BN.chain(svg, 1130, 2);
          K.pop(tl, ch, C.firstbox - 0.2);
          var x = K.cross(svg, 940, 1080, 22);
          K.popIn(tl, x, C.limit - 0.1);
          K.popIn(tl, G.pill(svg, 840, 1260, "BOTTLENECK", { align: "mid", size: 32, h: 58 }), C.bottleneck - 0.12);
          K.reveal(tl, K.txt(svg, 540, 1400, "OFTEN THE DATABASE", "lab-fg mid"), C.often - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
