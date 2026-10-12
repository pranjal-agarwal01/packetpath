<!DOCTYPE html>
<html>
  <head><meta charset="UTF-8"></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .it { font: 500 40px "Geist", sans-serif; letter-spacing: -0.01em; }
        .it-dim { fill: #6e6e6c; }
        .it-fg { fill: #f2f2f0; }
        .it-inv { fill: #050505; font-weight: 600; }
        .rail { stroke: #3c3c3a; stroke-width: 2.4; }
        .nd { fill: #4a4a48; }
        .nd-on { fill: #f2f2f0; }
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
          var ITEMS = ["URL typed", "DNS lookup", "TCP handshake", "TLS encryption", "HTTP request", "Server response", "Render"];
          var CUE = [C.url, C.dns, C.tcp, C.tls, C.request, C.server, C.render];

          document.fonts.load('600 40px "Geist"').then(function () {
            var rail = el("path", { d: "M150 992V1422", class: "rail" }, svg);
            G.draw(tl, rail, Math.max(0.1, C.flow - 0.35), 0.5);
            var rows = ITEMS.map(function (txt, i) {
              var y = 1018 + i * 66, g = el("g", {}, svg);
              var nd = el("circle", { cx: 150, cy: y - 13, r: 7, class: "nd" }, g);
              var dim = el("text", { x: 196, y: y, class: "it it-dim", "data-layout-allow-overlap": "" }, g); dim.textContent = txt;
              var fg = el("text", { x: 196, y: y, class: "it it-fg", opacity: 0, "data-layout-allow-overlap": "" }, g); fg.textContent = txt;
              var pill = el("g", { opacity: 0 }, g);
              var probe = el("text", { x: 196, y: y, class: "it it-inv", "data-layout-allow-overlap": "" }, pill); probe.textContent = txt;
              var w = probe.getComputedTextLength();
              pill.insertBefore(el("rect", { x: 182, y: y - 44, width: w + 28, height: 58, rx: 8, class: "pill" }), probe);
              var on = el("circle", { cx: 150, cy: y - 13, r: 8, class: "nd-on", opacity: 0 }, g);
              tl.fromTo(g, { opacity: 0, x: -14 }, { opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }, Math.max(0.1, C.flow - 0.3) + i * 0.05);
              return { fg: fg, dim: dim, pill: pill, on: on };
            });
            rows.forEach(function (r, i) {
              var t = CUE[i] - 0.04;
              tl.fromTo([r.pill, r.on], { opacity: 0 }, { opacity: 1, duration: 0.14, ease: "power2.out" }, t);
              tl.fromTo(r.dim, { opacity: 1 }, { opacity: 0, duration: 0.1 }, t);
              if (i < rows.length - 1) {
                var nt = CUE[i + 1] - 0.04;
                tl.fromTo(r.pill, { opacity: 1 }, { opacity: 0, duration: 0.14, immediateRender: false }, nt);
                tl.fromTo(r.fg, { opacity: 0 }, { opacity: 1, duration: 0.14, immediateRender: false }, nt);
              }
            });

            // group brackets: the same halves as the strip
            function group(y0, y1, label, at) {
              var g = el("g", {}, svg);
              el("path", { d: "M872 " + y0 + "H884V" + y1 + "H872", class: "ln" }, g);
              el("text", { x: 860, y: (y0 + y1) / 2 + 10, class: "lab end" }, g).textContent = label;
              tl.fromTo(g, { opacity: 0, x: 12 }, { opacity: 1, x: 0, duration: 0.4, ease: "power3.out" }, at);
            }
            group(986, 1226, "FIND & CONNECT", CUE[0] + 0.1);
            group(1250, 1424, "GET THE PAGE", CUE[4] + 0.1);

            G.seam(tl, document.getElementById("__ID__-pw"), C);
            window.__timelines["__ID__"] = tl;
          });
        })();
      </script>
    </template>
  </body>
</html>
