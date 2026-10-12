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
          // The cache appears next to the server, and a copy goes into it.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var r = CS.scene(svg);
          tl.fromTo(r.cache.g, { opacity: 0, y: -24 }, { opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }, C.memory - 0.3);
          tl.fromTo(r.caLine, { opacity: 0 }, { opacity: 1, duration: 0.35 }, C.memory);
          var it = CS.item(svg);
          var t = CS.travel(tl, r, CS.SV, [[CS.CA, 0.45]], C.copy - 0.05);
          tl.fromTo(it, { opacity: 0, y: -10 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, t - 0.1);
          var redis = G.pill(svg, 790, 1250, "e.g. REDIS", { align: "mid", size: 26, outline: true });
          tl.fromTo(redis, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, C.redis - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
