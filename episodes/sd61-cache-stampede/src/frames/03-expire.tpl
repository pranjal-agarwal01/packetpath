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
          // Then its timer runs out, and every request in that moment misses the cache.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var cr = ST.crowd(svg, 130, 1080, 3, 5, 44);
          var ca = ST.cache(svg, 500, 1170, "trending:1");
          var t = el("g", {}, svg);
          el("circle", { cx: 500, cy: 1360, r: 44, class: "ring" }, t);
          K.seg(t, [500, 1360], [500, 1330], "ln-fg");
          K.seg(t, [500, 1360], [524, 1360], "ln-fg");
          K.pop(tl, t, C.timer - 0.2);
          K.fade(tl, ca.row, C.runs - 0.05, 1, 0.1, 0.3);
          var miss = el("g", {}, svg);
          K.cross(miss, 760, 1170, 30);
          K.txt(miss, 760, 1250, "MISS", "lab-fg mid");
          K.popIn(tl, miss, C.misses - 0.1);
          cr.dots.forEach(function (dt, i) { K.fade(tl, dt, C.every - 0.1 + i * 0.03, 0.4, 1, 0.2); });

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
