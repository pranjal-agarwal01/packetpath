<!DOCTYPE html>
<html>
  <head><meta charset="UTF-8"></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .key-base { fill: none; stroke: #4a4a48; stroke-width: 2.6; }
        .key-top { fill: #0b0b0b; stroke: #f2f2f0; stroke-width: 3; }
        .key-t { font: 500 52px "Geist Mono", monospace; fill: #f2f2f0; letter-spacing: 0.04em; text-anchor: middle; }
        .sum { font: 400 32px "Geist Mono", monospace; fill: #8c8c8a; letter-spacing: 0.06em; text-anchor: middle; }
        .ripple { fill: none; stroke: #f2f2f0; stroke-width: 2; }
      </style>
      <div id="root" data-composition-id="__ID__" data-width="1080" data-height="1920">
        <div id="__ID__-pw" class="pw"><svg id="__ID__-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg" /></div>
      </div>
      <script>
        /*__LIB__*/
        /*__CUES__*/
        (function () {
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          // the enter key from the hook, held centre
          var key = el("g", {}, svg);
          el("rect", { x: 340, y: 1106, width: 400, height: 150, rx: 24, class: "key-base" }, key);
          var top = el("g", {}, key);
          el("rect", { x: 340, y: 1088, width: 400, height: 148, rx: 24, class: "key-top" }, top);
          el("text", { x: 540, y: 1180, class: "key-t" }, top).textContent = "enter ⏎";
          var rip = el("circle", { cx: 540, cy: 1162, r: 40, class: "ripple", opacity: 0 }, svg);
          var sum = el("text", { x: 540, y: 1340, class: "sum" }, svg);
          sum.textContent = "7 steps · ≈ 450 ms";

          tl.fromTo(key, { opacity: 0, scale: 0.85, svgOrigin: "540 1170" }, { opacity: 1, scale: 1, duration: 0.5, ease: "power3.out" }, 0.1);
          tl.fromTo(top, { y: 0 }, { y: 16, duration: 0.09, ease: "power2.in" }, C.enter);
          tl.fromTo(top, { y: 16 }, { y: 0, duration: 0.35, ease: "back.out(2)", immediateRender: false }, C.enter + 0.09);
          tl.fromTo(rip, { attr: { r: 60 }, opacity: 0.6 }, { attr: { r: 330 }, opacity: 0, duration: 0.8, ease: "power2.out", immediateRender: false }, C.enter + 0.05);
          tl.fromTo(sum, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, C.enter + 0.25);

          // follow: next episode
          var next = G.pill(svg, 540, 1430, "NEXT · SYSTEM DESIGN 02 →", { align: "mid", outline: true });
          tl.fromTo(next, { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, C.follow - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
