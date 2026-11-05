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
          // Five oh three: service unavailable. The server is overloaded or down for maintenance.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          SC.big(svg, "503");
          K.popIn(tl, SC.answer(svg, "SERVICE UNAVAILABLE"), C.service - 0.12);
          var srv = K.server(svg, 540, 1350, 70, null);
          var ov = G.pill(svg, 330, 1360, "OVERLOADED", { align: "mid", size: 24, h: 44, outline: true });
          var mt = G.pill(svg, 750, 1360, "MAINTENANCE", { align: "mid", size: 24, h: 44, outline: true });
          K.pop(tl, ov, C.overloaded - 0.15);
          K.pop(tl, mt, C.maintenance - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
