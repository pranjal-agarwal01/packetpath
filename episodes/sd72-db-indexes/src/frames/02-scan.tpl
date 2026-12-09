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
          // Without one, the database scans the whole table, row by row.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var t = IX.table(svg, 200, 980, 680, 9);
          K.pop(tl, t, C.database - 0.15);
          var sc = el("rect", { x: 186, y: 974, width: 708, height: 36, rx: 8, class: "k-dash", opacity: 0 }, svg);
          tl.fromTo(sc, { opacity: 0 }, { opacity: 1, duration: 0.15 }, K.at(C.scans - 0.1));
          tl.fromTo(sc, { y: 0 }, { y: 272, duration: 1.8, ease: "none", immediateRender: false }, K.at(C.scans));
          K.pop(tl, G.pill(svg, 540, 1400, "READS EVERY ROW", { align: "mid", size: 30, h: 54, outline: true }), C.row - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
