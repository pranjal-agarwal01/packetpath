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
          // Your laptop asks a resolver, usually run by your internet provider.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var ln = DN.lapLine(lines);
          DN.laptop(top);
          var r = DN.resolver(top, "USUALLY YOUR ISP");
          r.sub.setAttribute("opacity", 0);
          tl.fromTo(r, { opacity: 0, y: -14 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, C.asks - 0.25);
          G.draw(tl, ln, C.asks - 0.25, 0.35);
          DN.travel(tl, req, [DN.LAP[0] + 70, DN.LAP[1] - 10], [[[DN.RES[0] - 50, DN.LAP[1] - 10], 0.45]], C.asks);
          DN.show(tl, r.sub, C.usually - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
