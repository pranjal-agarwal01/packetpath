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
          // Those point to Google's own name servers, the authoritative ones, which hold the real address.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          DN.fan(lines, 0, "ln-dim"); DN.fan(lines, 1, "ln-dim");
          var f = DN.fan(lines, 2);
          DN.resolver(top);
          [0, 1].forEach(function (k) { DN.ns(top, k).setAttribute("opacity", 0.4); });
          var g = DN.ns(top, 2);
          DN.pop(tl, g, C.googles - 0.2);
          G.draw(tl, f, C.name - 0.1, 0.35);
          DN.travel(tl, req, DN.OUT, [[DN.inPt(2), 0.45]], C.name + 0.2);
          g.sub.setAttribute("opacity", 0);
          tl.fromTo(g.sub, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.authoritative - 0.1);
          var real = G.pill(svg, 120, 1110, "HOLDS THE REAL ADDRESS", { size: 30, h: 54 });
          DN.pop(tl, real, C.real - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
