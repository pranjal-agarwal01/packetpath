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
          // Fix two, a circuit breaker: after enough failures, stop calling B for a while and fail fast.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var a = CF.svc(top, 330, "A"), b = CF.svc(top, 750, "B");
          CF.slowNow(b);
          // the link, broken by a switch in the middle
          var x0 = 330 + CF.W / 2 + 10, x1 = 750 - CF.W / 2 - 12, s0 = 506, s1 = 574, Y = CF.Y;
          el("path", { d: "M" + x0 + " " + Y + "H" + s0 + "M" + s1 + " " + Y + "H" + x1, class: "ln" }, lines);
          G.arrowHead(lines, x1, Y, 0, "ln");
          var sw = el("g", {}, svg);
          el("circle", { cx: s0, cy: Y, r: 7, class: "sw-dot" }, sw);
          el("circle", { cx: s1, cy: Y, r: 7, class: "sw-dot" }, sw);
          var lever = el("path", { d: "M" + s0 + " " + Y + "L" + s1 + " " + Y, class: "sw-lev" }, sw);
          var name = el("text", { x: 540, y: Y + 120, class: "lab-fg mid" }, sw);
          name.textContent = "CIRCUIT BREAKER";
          tl.fromTo(sw, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, C.circuit - 0.2);
          // failures: two calls reach slow B and fail
          [0, 1].forEach(function (k) {
            var t = C.failures - 0.5 + k * 0.42;
            CF.travel(tl, req, [x0, Y], [[[x1, Y], 0.35]], t);
          });
          var no = CF.cross(svg, 750, 1170);
          CF.popX(tl, no, C.failures + 0.15);
          // stop: the breaker opens
          tl.fromTo(lever, { rotation: 0, svgOrigin: s0 + " " + Y }, { rotation: -38, svgOrigin: s0 + " " + Y, duration: 0.35, ease: "back.out(2)", immediateRender: false }, C.stop - 0.05);
          // fail fast: the next call bounces straight back at the open breaker
          CF.travel(tl, req, [x0, Y], [[[s0 - 14, Y], 0.22], [[x0, Y], 0.22]], C.fail - 0.35);
          var fast = G.pill(svg, 540, 1440, "OPEN · FAIL FAST", { align: "mid", size: 28 });
          CF.pop(tl, fast, C.fast - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
