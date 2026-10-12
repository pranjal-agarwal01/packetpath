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
          // A CDN puts copies on edge servers in many cities.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          CD.origin(top);
          var ls = CD.EDGES.map(function (e) { return CD.seg(lines, CD.ORIGIN, e, "ln-dim"); });
          var es = [0, 1, 2].map(function (k) { return CD.edge(top, k); });
          var its = [0, 1, 2].map(function (k) { return CD.item(top, k); });
          es.forEach(function (g, k) { tl.fromTo(g, { opacity: 0, y: 18 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, C.edge - 0.2 + k * 0.15); });
          ls.forEach(function (l, k) { tl.fromTo(l, { opacity: 0 }, { opacity: 1, duration: 0.3 }, C.edge + k * 0.15); });
          CD.EDGES.forEach(function (e, k) {
            var t = CD.travel(tl, req, CD.ORIGIN, [[e, 0.45]], C.cities - 0.1 + k * 0.12);
            tl.fromTo(its[k], { opacity: 0, y: -8 }, { opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }, t - 0.08);
          });
          var cdn = G.pill(svg, 540, 1458, "CDN · CONTENT DELIVERY NETWORK", { align: "mid", size: 26 });
          tl.fromTo(cdn, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, C.cdn - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
