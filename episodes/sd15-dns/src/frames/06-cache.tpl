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
          // The resolver hands the IP address back to your laptop and caches it, so next time it skips the trip.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          DN.lapLine(lines); DN.fan(lines, 2, "ln-dim");
          var col = el("g", {}, top);
          [0, 1, 2].forEach(function (k) { DN.ns(col, k, k === 2); });
          col.setAttribute("opacity", 0.4);
          DN.laptop(top);
          DN.resolver(top);
          var ip = G.pill(req, 0, 0, "IP ADDRESS", { align: "mid", size: 26, h: 44 });
          ip.setAttribute("opacity", 0);
          DN.travel(tl, req, DN.inPt(2), [[[DN.RES[0] + 20, DN.RES[1] - 120], 0.5], [[DN.LAP[0] + 10, DN.LAP[1] - 90], 0.6]], C.hands - 0.3, ip);
          var cached = G.pill(svg, DN.RES[0], 1420, "CACHED", { align: "mid", size: 28, outline: true });
          DN.pop(tl, cached, C.caches - 0.1);
          var skip = G.pill(svg, 120, 1110, "NEXT TIME: NO TRIP", { size: 30, h: 54 });
          DN.pop(tl, skip, C.skips - 0.1);
          tl.fromTo(col, { opacity: 0.4 }, { opacity: 0.15, duration: 0.4, immediateRender: false }, C.skips);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
