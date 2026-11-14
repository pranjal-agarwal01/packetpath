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
          // A popular item sits in the cache, so the database barely sees its traffic.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var cr = ST.crowd(svg, 130, 1080, 3, 5, 44);
          var ca = ST.cache(svg, 500, 1170, "trending:1");
          K.pop(tl, ca, C.cache - 0.2);
          var a = K.arrow(svg, [250, 1170], [365, 1170]);
          K.drawArrow(tl, a, C.popular - 0.1);
          var d = K.db(svg, 860, 1110, 70, 100, "DATABASE");
          K.fade(tl, d, C.database - 0.1, 1, 0.35, 0.4);
          K.pop(tl, K.txt(svg, 860, 1330, "BARELY TOUCHED", "lab mid sm"), C.barely - 0.15);
          K.pop(tl, G.pill(svg, 500, 1440, "HIT, HIT, HIT", { align: "mid", size: 28, h: 50 }), C.popular + 0.4);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
