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
          // Not cached, so the resolver starts at a root server: who handles .com?
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          DN.lapLine(lines, "ln-dim");
          var f = DN.fan(lines, 0);
          var lap = DN.laptop(top); lap.setAttribute("opacity", 0.35);
          DN.resolver(top);
          var root = DN.ns(top, 0);
          DN.pop(tl, root, C.root - 0.3);
          G.draw(tl, f, C.root - 0.3, 0.4);
          DN.travel(tl, req, DN.OUT, [[DN.inPt(0), 0.5]], C.root);
          var q = DN.bubble(svg, 120, 1110, "WHO HANDLES .COM?", { size: 30, tail: "right" });
          DN.pop(tl, q, C.who - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
