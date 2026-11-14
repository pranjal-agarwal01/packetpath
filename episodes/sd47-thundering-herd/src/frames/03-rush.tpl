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
          // The moment it's up, every client rushes in together, in the same second.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), mv = el("g", {}, svg);
          var ys = [1080, 1160, 1240, 1320];
          ys.forEach(function (y) { K.seg(lines, [300, y], [700, 1200], "ln-dim"); });
          ys.forEach(function (y) { K.person(svg, 220, y - 10, 0.36, false); });
          var srv = K.server(svg, 820, 1180, 100, "SERVER");
          ys.forEach(function (y) { K.travel(tl, K.packet(mv), [300, y - 20], [700, 1180], C.rushes - 0.15, 0.7); });
          K.pop(tl, G.pill(svg, 540, 1440, "THE SAME SECOND", { align: "mid", size: 30, h: 54 }), C.same - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
