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
          // Four servers to five: four in five keys change server, and the cache goes cold.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg);
          var H = [7, 12, 3, 18, 25], XS = [290, 415, 540, 665, 790], KY = 1150;
          [0, 1, 2, 3].forEach(function (k) { CH.server(top, k); });
          var s5 = CH.server(top, 4);
          tl.fromTo(s5, { opacity: 0, y: -30 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, C.f5 - 0.1);
          H.forEach(function (h, i) {
            var x = XS[i], a = h % 4, b = h % 5;
            var old = CH.wireTo(lines, x, KY, a);
            CH.dot(top, x, KY);
            if (a === b) return;
            var nu = CH.wireTo(lines, x, KY, b, "ln-fg"), lit = CH.dot(top, x, KY, "kdot-on");
            nu.setAttribute("opacity", 0); lit.setAttribute("opacity", 0);
            CH.hide(tl, old, C.n4 - 0.1 + i * 0.08, 0.2);
            CH.show(tl, nu, C.n4 + i * 0.08, 0.25);
            CH.show(tl, lit, C.n4 + i * 0.08, 0.2);
          });
          var m4 = G.pill(svg, 540, 1060, "hash mod 4", { align: "mid", size: 30 });
          var m5 = G.pill(svg, 540, 1060, "hash mod 5", { align: "mid", size: 30 });
          CH.swap(tl, m4, m5, C.f5);
          var mv = G.pill(svg, 540, 1478, "4 IN 5 KEYS MOVE", { align: "mid", size: 28 });
          var cold = G.pill(svg, 540, 1478, "CACHE GOES COLD", { align: "mid", size: 28, outline: true });
          CH.pop(tl, mv, C.move - 0.1);
          CH.swap(tl, mv, cold, C.cold - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
