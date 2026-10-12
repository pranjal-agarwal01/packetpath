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
          // Cache miss: not there, so the server asks the database, then saves a copy for next time.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var r = CS.scene(svg);
          var no = CS.cross(svg, 880, 1032);
          var it = CS.item(svg);
          CS.travel(tl, r, CS.B, [[CS.SV, 0.25], [CS.CA, 0.3]], C.not - 0.35);
          tl.fromTo(no, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.there - 0.05);
          var miss = G.pill(svg, 790, 1250, "CACHE MISS", { align: "mid", size: 28, outline: true });
          tl.fromTo(miss, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, C.miss - 0.05);
          // to the database and back
          CS.travel(tl, r, CS.SV, [[CS.DB, 0.55], [CS.SV, 0.45]], C.asks - 0.15);
          CS.lit(tl, r.dbLit, C.asks - 0.15, 1.0);
          // save a copy, then answer
          tl.fromTo([no, miss], { opacity: 1 }, { opacity: 0, duration: 0.25, immediateRender: false }, C.saves - 0.1);
          var s = CS.travel(tl, r, CS.SV, [[CS.CA, 0.4]], C.saves - 0.05);
          tl.fromTo(it, { opacity: 0, y: -10 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, s - 0.1);
          CS.travel(tl, r, CS.SV, [[CS.B, 0.3]], C.next);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
