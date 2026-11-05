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
          // A server slows down, requests time out, and every client tries again.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg);
          var srv = K.server(top, 820, 1210, 100, "SERVER");
          var ys = [1080, 1220, 1360];
          ys.forEach(function (y) { K.phone(top, 220, y, null, 0.62); });
          ys.forEach(function (y) { K.seg(lines, [270, y], [720, 1210], "ln"); });
          K.pop(tl, G.pill(svg, 820, 1060, "SLOW", { align: "mid", size: 28, h: 48 }), C.slows - 0.15);
          var xs = el("g", {}, svg);
          ys.forEach(function (y) { K.cross(xs, 495, (y + 1210) / 2, 18); });
          K.pop(tl, xs, C.time - 0.15);
          var rt = el("g", {}, svg);
          ys.forEach(function (y) { G.pill(rt, 330, y - 70, "AGAIN", { align: "mid", size: 22, h: 36 }); });
          K.pop(tl, rt, C.tries - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
