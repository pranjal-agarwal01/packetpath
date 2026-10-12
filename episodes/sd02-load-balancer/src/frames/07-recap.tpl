<!doctype html>
<html>
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .nm { font: 600 46px "Geist Mono", monospace; letter-spacing: 0.04em; }
        .dim { fill: #5e5e5c; }
        .on { fill: #f2f2f0; }
        .inv { fill: #050505; }
        .rail { stroke: #3c3c3a; stroke-width: 2.4; }
        .nd { fill: #4a4a48; }
        .nd-on { fill: #f2f2f0; }
      </style>
      <div id="root" data-composition-id="__ID__" data-width="1080" data-height="1920">
        <div id="__ID__-pw" class="pw"><svg id="__ID__-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"></svg></div>
      </div>
      <script>
        /*__LIB__*/
        /*__CUES__*/
        (function () {
          // Recap: the four names, one lit at a time as each is said.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });
          var ITEMS = ["LOAD BALANCER", "ROUND ROBIN", "HEALTH CHECKS", "HORIZONTAL SCALING"];
          var CUE = [C.balancer, C.robin, C.health, C.horizontal];
          var X = 200;

          var rail = el("path", { d: "M" + X + " 1010V1330", class: "rail" }, svg);
          G.draw(tl, rail, 0.05, 0.4);
          var rows = ITEMS.map(function (name, i) {
            var y = 1060 + i * 90, g = el("g", {}, svg);
            el("circle", { cx: X, cy: y - 15, r: 7, class: "nd" }, g);
            var on = el("circle", { cx: X, cy: y - 15, r: 9, class: "nd-on", opacity: 0 }, g);
            var w = name.length * 46 * 0.64 + 30;
            var chip = el("g", { opacity: 0 }, g);
            el("rect", { x: X + 32, y: y - 46, width: w, height: 62, rx: 8, class: "pill" }, chip);
            var nInv = el("text", { x: X + 48, y: y, class: "nm inv", "data-layout-allow-overlap": "" }, chip);
            nInv.textContent = name;
            var nDim = el("text", { x: X + 48, y: y, class: "nm dim", "data-layout-allow-overlap": "" }, g);
            nDim.textContent = name;
            var nOn = el("text", { x: X + 48, y: y, class: "nm on", opacity: 0, "data-layout-allow-overlap": "" }, g);
            nOn.textContent = name;
            tl.fromTo(g, { opacity: 0, x: -16 }, { opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }, 0.05 + i * 0.05);
            return { chip: chip, dim: nDim, on: nOn, nd: on };
          });
          rows.forEach(function (r, i) {
            var t = CUE[i] - 0.12;
            tl.fromTo([r.chip, r.nd], { opacity: 0 }, { opacity: 1, duration: 0.1 }, t);
            tl.fromTo(r.dim, { opacity: 1 }, { opacity: 0, duration: 0.08 }, t);
            var nt = i < rows.length - 1 ? CUE[i + 1] - 0.12 : C.address - 0.1;
            tl.fromTo(r.chip, { opacity: 1 }, { opacity: 0, duration: 0.1, immediateRender: false }, nt);
            tl.fromTo(r.on, { opacity: 0 }, { opacity: 1, duration: 0.1, immediateRender: false }, nt);
          });

          // "One address, a million users."
          var sum = G.pill(svg, 540, 1460, "ONE ADDRESS · A MILLION USERS", { align: "mid", size: 30 });
          tl.fromTo(sum, { opacity: 0, scale: 0.6, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }, C.address - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
