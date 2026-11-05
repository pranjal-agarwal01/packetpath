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
          // Hook (and the cover): two slow seconds, and your own retries keep the service from recovering.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var two = G.pill(svg, 540, 1050, "2 SLOW SECONDS", { align: "mid", size: 30, h: 54, outline: true });
          var srv = K.server(svg, 540, 1180, 100, null);
          var load = K.meter(svg, 330, 1320, 420, 1);
          K.txt(svg, 540, 1380, "LOAD: STUCK AT 100%", "lab-fg mid");
          [[200, 1150], [880, 1150]].forEach(function (p) { K.phone(svg, p[0], p[1], null, 0.7); });
          K.arrow(svg, [250, 1150], [440, 1170]);
          K.arrow(svg, [830, 1150], [640, 1170]);
          var pill = G.pill(svg, 540, 1460, "YOUR RETRIES KEEP IT DOWN", { align: "mid", size: 30, h: 54 });
          K.punch(tl, two, C.slow - 0.05, 1.06);
          K.punch(tl, load, C.retries - 0.05, 1.05);
          K.punch(tl, pill, C.recover - 0.05, 1.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
