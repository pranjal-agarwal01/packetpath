<!doctype html>
<html>
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .nm { font: 600 40px "Geist Mono", monospace; letter-spacing: 0.02em; }
        .ds { font: 500 36px "Geist", sans-serif; }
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
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });
          var ITEMS = [["URL", "read the address"], ["DNS", "find the IP"], ["TCP", "say hello"], ["TLS", "lock it up"],
            ["HTTP", "ask for the page"], ["SERVER", "build the page"], ["RENDER", "paint the pixels"]];
          var CUE = [C.url, C.dns, C.tcp, C.tls, C.http, C.server, C.render];

          var rail = el("path", { d: "M150 978V1394", class: "rail" }, svg);
          G.draw(tl, rail, 0.05, 0.4);
          var rows = ITEMS.map(function (it, i) {
            var y = 1004 + i * 64, g = el("g", {}, svg);
            el("circle", { cx: 150, cy: y - 13, r: 7, class: "nd" }, g);
            var on = el("circle", { cx: 150, cy: y - 13, r: 9, class: "nd-on", opacity: 0 }, g);
            // name chip: dim copy, then an inverted pill while it is being said, then white
            var w = it[0].length * 40 * 0.62 + 28;
            var chip = el("g", { opacity: 0 }, g);
            el("rect", { x: 180, y: y - 42, width: w, height: 56, rx: 8, class: "pill" }, chip);
            var nInv = el("text", { x: 194, y: y, class: "nm inv", "data-layout-allow-overlap": "" }, chip);
            nInv.textContent = it[0];
            var nDim = el("text", { x: 194, y: y, class: "nm dim", "data-layout-allow-overlap": "" }, g);
            nDim.textContent = it[0];
            var nOn = el("text", { x: 194, y: y, class: "nm on", opacity: 0, "data-layout-allow-overlap": "" }, g);
            nOn.textContent = it[0];
            var ds = el("text", { x: 400, y: y, class: "ds on", opacity: 0 }, g);
            ds.textContent = it[1];
            tl.fromTo(g, { opacity: 0, x: -16 }, { opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }, 0.05 + i * 0.04);
            return { chip: chip, dim: nDim, on: nOn, ds: ds, nd: on };
          });
          rows.forEach(function (r, i) {
            var t = CUE[i] - 0.05;
            tl.fromTo([r.chip, r.nd], { opacity: 0 }, { opacity: 1, duration: 0.1 }, t);
            tl.fromTo(r.dim, { opacity: 1 }, { opacity: 0, duration: 0.08 }, t);
            tl.fromTo(r.ds, { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.25, ease: "power3.out" }, t);
            if (i < rows.length - 1) {
              var nt = CUE[i + 1] - 0.05;
              tl.fromTo(r.chip, { opacity: 1 }, { opacity: 0, duration: 0.1, immediateRender: false }, nt);
              tl.fromTo(r.on, { opacity: 0 }, { opacity: 1, duration: 0.1, immediateRender: false }, nt);
            }
          });

          // "Seven steps, under a second."
          var sum = G.pill(svg, 540, 1470, "7 STEPS · UNDER 1 SECOND", { align: "mid", size: 30 });
          tl.fromTo(sum, { opacity: 0, scale: 0.5, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2.2)" }, C.seven - 0.05);

          G.punches(tl, svg, [C.seven]);
          G.seam(tl, document.getElementById("__ID__-pw"), C, "up");
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
