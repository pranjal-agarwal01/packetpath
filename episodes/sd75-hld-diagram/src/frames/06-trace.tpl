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
          // Then trace one request through every box, out loud.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          HD.upto(svg, 5);
          var pk = K.packet(svg, 24);
          var t = K.travel(tl, pk, [140, HD.Y - 20], [380, HD.Y - 20], C.trace, 0.5);
          t = K.travel(tl, pk, [380, HD.Y - 20], [630, HD.Y - 20], t, 0.5);
          t = K.travel(tl, pk, [630, HD.Y - 20], [920, HD.Y - 140], t, 0.5);
          K.popIn(tl, G.pill(svg, 540, 1450, "SAY EACH HOP OUT LOUD", { align: "mid", size: 28, h: 52 }), C.loud - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
