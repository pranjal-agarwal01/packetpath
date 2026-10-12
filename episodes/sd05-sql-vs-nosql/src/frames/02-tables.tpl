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
          // SQL: tables, rows and columns, with a fixed shape.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var t = SQ.table(svg, 200, 1060, [120, 300, 260], ["id", "name", "city"],
            [["1", "Asha", "Pune"], ["2", "Ravi", "Delhi"], ["3", "Meera", "Goa"]], "USERS");
          t.rows.forEach(function (r, i) {
            tl.fromTo(r.hi, { opacity: 0 }, { opacity: 1, duration: 0.15 }, C.rows + i * 0.12);
            tl.fromTo(r.hi, { opacity: 1 }, { opacity: 0, duration: 0.3, immediateRender: false }, C.rows + 0.5 + i * 0.12);
          });
          t.hcells.forEach(function (h, i) { SQ.pulse(tl, h, C.columns + i * 0.1, 1.15); });
          var fixed = G.pill(svg, 540, 1440, "FIXED SHAPE · SCHEMA", { align: "mid", size: 28 });
          SQ.pop(tl, fixed, C.fixed - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
