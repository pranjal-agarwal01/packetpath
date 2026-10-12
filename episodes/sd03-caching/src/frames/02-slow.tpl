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
          // The slow trip: no cache yet, the request goes all the way to the database and back.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var r = CS.scene(svg, { cache: false });
          var slow = G.pill(svg, 640, 1255, "SLOW", { align: "mid", size: 28 });
          tl.fromTo(slow, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, C.slow - 0.05);
          var t0 = C.goes - 0.1, down = Math.max(0.6, C.database - t0 - 0.3);
          CS.travel(tl, r, CS.B, [[CS.SV, 0.3], [CS.DB, down]], t0);
          CS.lit(tl, r.dbLit, t0 + 0.3, down + 1.2);
          CS.travel(tl, r, CS.DB, [[CS.SV, 0.9], [CS.B, 0.3]], C.trip - 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
