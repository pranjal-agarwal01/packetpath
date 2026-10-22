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
          // A calls B; then B takes five seconds per answer instead of fifty milliseconds.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var a = CF.svc(top, 330, "A"), b = CF.svc(top, 750, "B");
          var l = CF.link(lines, a, b);
          // a normal, quick round trip
          CF.travel(tl, req, [l.x0, CF.Y], [[[l.x1, CF.Y], 0.3], [[l.x0, CF.Y], 0.3]], C.calls - 0.05);
          CF.goSlow(tl, b, C.starts - 0.1);
          var five = G.pill(svg, 540, 1080, "5 SECONDS PER ANSWER", { align: "mid", size: 28 });
          CF.pop(tl, five, C.five - 0.05);
          var ex = el("text", { x: 540, y: 1136, class: "lab mid ex" }, svg);
          ex.textContent = "EXAMPLE NUMBERS";
          CF.pop(tl, ex, C.five + 0.2);
          // the slow trip: the packet crawls to B
          CF.travel(tl, req, [l.x0, CF.Y], [[[l.x1, CF.Y], 1.6]], C.five + 0.1);
          var was = G.pill(svg, 540, 1440, "NORMALLY 50 ms", { align: "mid", size: 28, outline: true });
          CF.pop(tl, was, C.fifty - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
