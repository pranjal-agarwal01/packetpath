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
          // Hook (and the cover): never let every client reconnect at once.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg);
          [1080, 1170, 1260, 1350].forEach(function (y) { K.arrow(lines, [470, y], [700, 1215], "ln"); });
          var h = TH.herd(svg, 170, 1090, 3, 4, 90, 90, 0.42, false);
          var srv = K.server(svg, 820, 1190, 100, "YOUR SERVER");
          var q = G.pill(svg, 540, 1450, "ALL AT ONCE", { align: "mid", size: 30, h: 54 });
          K.punch(tl, h, C.every - 0.05, 1.05);
          K.punch(tl, q, C.once - 0.05, 1.06);
          K.punch(tl, srv, C.crash - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
