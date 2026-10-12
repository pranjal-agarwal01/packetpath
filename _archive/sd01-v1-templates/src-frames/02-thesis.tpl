<!DOCTYPE html>
<html>
  <head><meta charset="UTF-8"></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .big { font: 600 236px "Geist", sans-serif; fill: #f2f2f0; letter-spacing: -0.04em; }
        .big2 { font: 600 150px "Geist", sans-serif; fill: #f2f2f0; letter-spacing: -0.03em; }
        .unit { font: 500 64px "Geist", sans-serif; fill: #8c8c8a; }
        .bar { stroke: #f2f2f0; stroke-width: 8; stroke-linecap: round; }
        .tk { stroke: #f2f2f0; stroke-width: 3; }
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

          // two stats
          var left = el("g", {}, svg);
          el("text", { x: 272, y: 1206, class: "lab-fg" }, left).textContent = "STEPS";
          var seven = el("text", { x: 112, y: 1210, class: "big" }, left);
          seven.textContent = "0";
          var right = el("g", {}, svg);
          el("text", { x: 960, y: 1030, class: "lab end" }, right).textContent = "END TO END";
          var under = el("text", { x: 960, y: 1210, class: "big2 end" }, right);
          under.textContent = "< 1 s";

          var N = { v: 0 };
          function setN() { seven.textContent = String(Math.round(N.v)); }
          tl.fromTo(left, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, Math.max(0, C.seven - 0.25));
          tl.fromTo(N, { v: 0 }, { v: 7, duration: 0.6, ease: "power2.out", onUpdate: setN }, C.seven);
          tl.fromTo(right, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, C.under - 0.1);

          // time bar: seven ticks pile into the first half of one second
          var X = function (ms) { return 130 + 820 * ms / 1000; };
          var base = el("path", { d: "M130 1414H950", class: "ln-dim" }, svg);
          var lbl0 = el("text", { x: 130, y: 1468, class: "mono" }, svg); lbl0.textContent = "0 ms";
          var lbl1 = el("text", { x: 950, y: 1468, class: "mono end" }, svg); lbl1.textContent = "1 s";
          G.draw(tl, base, C.seven, 0.6);
          tl.fromTo([lbl0, lbl1], { opacity: 0 }, { opacity: 1, duration: 0.3 }, C.seven + 0.2);
          [0, 30, 60, 90, 120, 220, 450].forEach(function (ms, k) {
            var t = el("path", { d: "M" + X(ms).toFixed(1) + " 1400V1428", class: "tk" }, svg);
            tl.fromTo(t, { opacity: 0, y: -26 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, C.seven + 0.15 + k * 0.07);
          });
          var bar = el("path", { d: "M130 1414H" + X(450).toFixed(1), class: "bar" }, svg);
          G.draw(tl, bar, C.under, 0.7, "power2.out");
          var brk = el("path", { d: "M130 1382V1366H" + X(450).toFixed(1) + "V1382", class: "ln" }, svg);
          G.draw(tl, brk, C.under + 0.3, 0.45);
          var p = G.pill(svg, (130 + X(450)) / 2, 1320, "≈ 450 ms · typical", { align: "mid" });
          tl.fromTo(p, { opacity: 0, scale: 0.7, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.7)" }, C.second - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
