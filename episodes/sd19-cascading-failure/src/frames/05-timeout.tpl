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
          // Fix one, a timeout: if B doesn't answer fast, A gives up and moves on.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var a = CF.svc(top, 330, "A"), b = CF.svc(top, 750, "B");
          var l = CF.link(lines, a, b);
          CF.slowNow(b);
          // a stopwatch over the link
          var sw = el("g", {}, svg), cx = 540, cy = 1104;
          el("circle", { cx: cx, cy: cy, r: 40, class: "watch" }, sw);
          el("rect", { x: cx - 10, y: cy - 58, width: 20, height: 12, rx: 3, class: "watch-b" }, sw);
          var arc = el("circle", { cx: cx, cy: cy, r: 30, class: "watch-arc", transform: "rotate(-90 " + cx + " " + cy + ")" }, sw);
          var hand = el("path", { d: "M" + cx + " " + cy + "V" + (cy - 26), class: "watch-h" }, sw);
          el("text", { x: cx + 62, y: cy + 10, class: "lab-fg" }, sw).textContent = "TIMEOUT";
          var circ = 2 * Math.PI * 30;
          arc.setAttribute("stroke-dasharray", circ.toFixed(1) + " " + circ.toFixed(1));
          arc.setAttribute("stroke-dashoffset", circ.toFixed(1));
          tl.fromTo(sw, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, C.timeout - 0.2);
          // a request goes out; the stopwatch runs out before B answers; A gives up
          var t0 = C.answer - 0.6, run = Math.max(0.9, C.gives - 0.1 - t0);
          CF.travel(tl, req, [l.x0, CF.Y], [[[l.x1, CF.Y], 0.5], [[l.x1, CF.Y], run - 0.5], [[l.x0, CF.Y], 0.35]], t0);
          tl.fromTo(arc, { attr: { "stroke-dashoffset": circ } }, { attr: { "stroke-dashoffset": 0 }, duration: run, ease: "none", immediateRender: false }, t0);
          tl.fromTo(hand, { rotation: 0, svgOrigin: cx + " " + cy }, { rotation: 360, svgOrigin: cx + " " + cy, duration: run, ease: "none", immediateRender: false }, t0);
          var give = G.pill(svg, 540, 1440, "GIVE UP, MOVE ON", { align: "mid", size: 28 });
          CF.pop(tl, give, C.gives - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
