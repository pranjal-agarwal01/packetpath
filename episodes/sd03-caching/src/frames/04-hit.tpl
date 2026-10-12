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
          // Cache hit: the copy is there, so the answer comes straight back. The database isn't touched.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var r = CS.scene(svg);
          var it = CS.item(svg);
          it.setAttribute("opacity", 1);
          var ok = CS.check(svg, 880, 1032);
          CS.travel(tl, r, CS.B, [[CS.SV, 0.28], [CS.CA, 0.32]], C.checks - 0.15);
          CS.lit(tl, r.caLit, C.checks + 0.13, 0.5);
          tl.fromTo(ok, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }, C.found);
          var hit = G.pill(svg, 790, 1250, "CACHE HIT", { align: "mid", size: 28 });
          tl.fromTo(hit, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, C.hit - 0.05);
          CS.travel(tl, r, CS.CA, [[CS.SV, 0.22], [CS.B, 0.22]], C.fast - 0.25);
          tl.fromTo(r.db, { opacity: 1 }, { opacity: 0.35, duration: 0.3, immediateRender: false }, C.checks);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
