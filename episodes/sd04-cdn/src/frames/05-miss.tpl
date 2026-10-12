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
          // Edge miss: it fetches from the origin once, then keeps a copy for everyone nearby.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          CD.origin(top);
          var ls = CD.EDGES.map(function (e) { return CD.seg(lines, CD.ORIGIN, e, "ln-dim"); });
          var lit = CD.seg(lines, CD.ORIGIN, CD.EDGES[0], "ln-fg"); lit.setAttribute("opacity", 0);
          CD.seg(lines, [236, 1360], CD.EDGES[0], "ln");
          [0, 1, 2].forEach(function (k) { CD.edge(top, k); });
          var mine = CD.item(top, 0);
          CD.item(top, 1).setAttribute("opacity", 1); CD.item(top, 2).setAttribute("opacity", 1);
          CD.phone(top, 200, 1390, 74, 120, "YOU");
          var no = CD.cross(svg, 392, 1228);
          tl.fromTo(no, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.yet - 0.1);
          tl.fromTo(lit, { opacity: 0 }, { opacity: 1, duration: 0.15, immediateRender: false }, C.fetches - 0.1);
          var t = CD.travel(tl, req, CD.ORIGIN, [[CD.EDGES[0], 0.6]], C.fetches - 0.05);
          var once = G.pill(svg, 590, 1150, "ONLY ONCE", { align: "mid", size: 26 });
          tl.fromTo(once, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, C.once - 0.05);
          tl.fromTo(mine, { opacity: 0, y: -8 }, { opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }, Math.max(t - 0.05, C.keeps - 0.1));
          tl.fromTo(no, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, Math.max(t - 0.05, C.keeps - 0.1));
          tl.fromTo(lit, { opacity: 1 }, { opacity: 0, duration: 0.3, immediateRender: false }, C.keeps + 0.2);
          CD.travel(tl, req, CD.EDGES[0], [[[236, 1350], 0.3]], C.everyone - 0.1);
          CD.travel(tl, req, CD.EDGES[0], [[[236, 1350], 0.3]], C.everyone + 0.3);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
