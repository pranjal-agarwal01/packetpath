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
          // Two: three web servers, one database, no replica. The database: lose it, and everything stops.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg);
          [300, 540, 780].forEach(function (x) { K.seg(lines, [x, 1150], [540, 1260], "ln"); });
          [300, 540, 780].forEach(function (x) { K.server(svg, x, 1060, 60, null); });
          var db = K.db(svg, 540, 1270, 80, 80, "ONE DATABASE", true);
          var nr = el("g", {}, svg);
          K.db(nr, 800, 1290, 50, 50, null, false);
          K.cross(nr, 850, 1280, 16);
          K.txt(nr, 800, 1400, "NO REPLICA", "lab mid sm");
          K.pop(tl, nr, C.replica - 0.15);
          SP.answer(tl, svg, 640, 1250, 0, C.db2);
          K.pop(tl, G.pill(svg, 540, 1470, "EVERYTHING STOPS", { align: "mid", size: 28, h: 50 }), C.everything - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
