<!doctype html>
<html>
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .chunk { fill: #f2f2f0; }
        .chunk-o { fill: none; stroke: #5e5e5c; stroke-width: 2; }
      </style>
      <div id="root" data-composition-id="__ID__" data-width="1080" data-height="1920">
        <div id="__ID__-pw" class="pw"><svg id="__ID__-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"></svg></div>
      </div>
      <script>
        /*__LIB__*/
        /*__SCENE__*/
        /*__CUES__*/
        (function () {
          // Videos come in small chunks, so playback starts before the whole file arrives.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          CD.seg(lines, [236, 1360], CD.EDGES[0], "ln");
          CD.edge(top, 0); CD.item(top, 0).setAttribute("opacity", 1);
          var ph = CD.phone(top, 200, 1390, 74, 120, "YOU");
          // the playback bar inside the phone
          el("path", { d: "M176 1432H224", class: "bar-t", style: "stroke-width:6" }, top);
          var bar = el("path", { d: "M176 1432H224", class: "bar-f", style: "stroke-width:6",
            "stroke-dasharray": "48 48", "stroke-dashoffset": 48 }, top);
          // the whole file as one strip, then as chunks
          var N = 6, W = 76, G0 = 6, X0 = 430, Y = 1080;
          el("text", { x: X0, y: Y - 22, class: "lab" }, top).textContent = "VIDEO FILE";
          var chunks = [];
          for (var k = 0; k < N; k++) {
            var g = el("g", {}, top);
            el("rect", { x: X0 + k * (W + G0), y: Y, width: W, height: 44, rx: 6, class: "chunk-o" }, g);
            var f = el("rect", { x: X0 + k * (W + G0), y: Y, width: W, height: 44, rx: 6, class: "chunk" }, g);
            chunks.push({ g: g, f: f, x: X0 + k * (W + G0) + W / 2 });
          }
          chunks.forEach(function (c, k) {
            tl.fromTo(c.g, { x: 0 }, { x: (k - 2.5) * 10, duration: 0.4, ease: "power2.out" }, C.chunks - 0.1);
          });
          var cut = G.pill(svg, 660, 1180, "SMALL CHUNKS", { align: "mid", size: 26 });
          tl.fromTo(cut, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, C.chunks);
          // chunks flow edge -> phone one after another; playback starts after the first
          var t0 = C.playback - 0.6;
          chunks.forEach(function (c, k) {
            var t = t0 + k * 0.42;
            tl.fromTo(c.f, { opacity: 1 }, { opacity: 0.15, duration: 0.2, immediateRender: false }, t);
            CD.travel(tl, req, [c.x, 1102], [[CD.EDGES[0], 0.3], [[236, 1350], 0.3]], t);
          });
          tl.fromTo(bar, { attr: { "stroke-dashoffset": 48 } }, { attr: { "stroke-dashoffset": 0 }, duration: Math.max(1.2, C.arrives_e - t0), ease: "none", immediateRender: false }, t0 + 0.6);
          CD.pulse(tl, ph.play, t0 + 0.6);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
