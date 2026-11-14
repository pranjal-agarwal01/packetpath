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
          // Hook (and the cover): stop drawing boxes first; design the API before the database.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var a = AP.api(svg, 140, 1020, 470, ["POST /photos", "GET  /feed", "POST /likes"]);
          var d = el("g", {}, svg);
          K.db(d, 820, 1080, 110, 120, "DATABASE");
          K.cross(svg, 900, 1050, 24);
          var p = G.pill(svg, 540, 1400, "API BEFORE DATABASE", { align: "mid", size: 32, h: 58 });
          K.punch(tl, p, C.api - 0.05, 1.06);
          K.punch(tl, a, C.design - 0.05, 1.04);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
