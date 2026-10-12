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
          // Your request goes to a nearby edge, not the faraway origin.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var og = CD.origin(top);
          CD.EDGES.forEach(function (e) { CD.seg(lines, CD.ORIGIN, e, "ln-dim"); });
          var near = CD.seg(lines, [236, 1360], CD.EDGES[0], "ln");
          [0, 1, 2].forEach(function (k) { CD.edge(top, k); CD.item(top, k).setAttribute("opacity", 1); });
          var ph = CD.phone(top, 200, 1390, 74, 120, "YOU");
          var tag = G.pill(svg, 330, 1185, "NEARBY EDGE", { align: "mid", size: 26 });
          tl.fromTo(tag, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, C.nearby - 0.05);
          var t = CD.travel(tl, req, [236, 1350], [[CD.EDGES[0], 0.35]], C.request - 0.1);
          CD.travel(tl, req, CD.EDGES[0], [[[236, 1350], 0.35]], Math.max(t + 0.15, C.short - 0.2));
          tl.fromTo(og, { opacity: 1 }, { opacity: 0.35, duration: 0.35, immediateRender: false }, C.origin - 0.1);
          CD.pulse(tl, ph.play, C.fast);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
