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
          // Sharding splits the data: users A to M on one machine, N to Z on another.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg);
          var whole = DB.cyl(top, 540, 1140, 150, 150, { rows: 4 });
          var L = el("g", { opacity: 0 }, top), R = el("g", { opacity: 0 }, top);
          DB.cyl(L, 300, 1140, 140, 150, { label: "A–M", rows: 2 });
          DB.cyl(R, 780, 1140, 140, 150, { label: "N–Z", rows: 2 });
          tl.fromTo(whole, { opacity: 1 }, { opacity: 0, duration: 0.25, immediateRender: false }, C.split - 0.1);
          tl.fromTo(L, { opacity: 0, x: 240 }, { opacity: 1, x: 0, duration: 0.5, ease: "power3.out", immediateRender: false }, C.split - 0.1);
          tl.fromTo(R, { opacity: 0, x: -240 }, { opacity: 1, x: 0, duration: 0.5, ease: "power3.out", immediateRender: false }, C.split - 0.1);
          var a = G.pill(svg, 300, 1060, "ASHA", { align: "mid", size: 26 });
          var r = G.pill(svg, 780, 1060, "RAVI", { align: "mid", size: 26 });
          tl.fromTo(a, { opacity: 0, y: -20 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, C.m - 0.1);
          tl.fromTo(r, { opacity: 0, y: -20 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, C.z - 0.1);
          var key = G.pill(svg, 540, 1462, "SPLIT BY KEY", { align: "mid", size: 28 });
          DB.pop(tl, key, C.another - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
