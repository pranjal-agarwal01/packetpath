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
          // Without a CDN: every viewer pulls from the one faraway origin. Slow.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          CD.origin(top);
          var ys = [1060, 1220, 1380];
          var ls = ys.map(function (y) { return CD.seg(lines, [230, y], CD.ORIGIN, "dash"); });
          ys.forEach(function (y) { CD.phone(top, 200, y, 56, 92); });
          el("text", { x: 200, y: 1462, class: "lab-fg mid" }, top).textContent = "VIEWERS";
          ls.forEach(function (l, i) { tl.fromTo(l, { opacity: 0.3 }, { opacity: 1, duration: 0.3 }, C.every + i * 0.1); });
          ys.forEach(function (y, i) { CD.travel(tl, req, CD.ORIGIN, [[[240, y], 1.7]], C.pull - 0.1 + i * 0.25); });
          var slow = G.pill(svg, 540, 1250, "SLOW", { align: "mid", size: 28 });
          tl.fromTo(slow, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, C.slow - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
