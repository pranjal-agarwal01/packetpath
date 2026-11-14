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
          // Hook (and the cover): never let a hot cache key expire on its own; your database pays.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var cr = ST.crowd(svg, 130, 1080, 3, 5, 44);
          var ca = el("g", {}, svg);
          K.card(ca, 470, 1170, 220, 130, null, { dash: true });
          K.txt(ca, 470, 1150, "CACHE", "lab mid");
          K.txt(ca, 470, 1200, "EXPIRED", "k-code-d mid");
          var arrows = el("g", {}, svg);
          [1100, 1170, 1240].forEach(function (y) { K.arrow(arrows, [590, y], [740, 1170]); });
          var d = K.db(svg, 850, 1110, 80, 110, "DATABASE", true);
          K.txt(svg, 540, 1440, "EVERYONE AT ONCE", "lab-fg mid");
          K.punch(tl, ca, C.expire - 0.05, 1.05);
          K.punch(tl, d, C.database - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
