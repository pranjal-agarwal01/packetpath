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
          // The feed must load fast? Add a cache. It can't go down? Add replicas.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var q1 = G.pill(svg, 330, 1110, "FEED MUST BE FAST?", { align: "mid", size: 26, h: 48, outline: true });
          var a1 = el("g", {}, svg);
          K.db(a1, 720, 1078, 46, 46, null, true);
          K.txt(a1, 860, 1120, "+ CACHE", "mono-fg mid");
          var q2 = G.pill(svg, 330, 1320, "CAN'T GO DOWN?", { align: "mid", size: 26, h: 48, outline: true });
          var a2 = el("g", {}, svg);
          [650, 740, 830].forEach(function (x, k) { K.db(a2, x, 1288, 34, 40, null, k === 0); });
          K.txt(a2, 740, 1405, "+ REPLICAS", "mono-fg mid");
          K.pop(tl, q1, C.feed - 0.15);
          K.pop(tl, a1, C.cache - 0.15);
          K.pop(tl, q2, C.down - 0.25);
          K.pop(tl, a2, C.replicas - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
