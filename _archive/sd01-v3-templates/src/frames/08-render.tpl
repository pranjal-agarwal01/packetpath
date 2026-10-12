<!DOCTYPE html>
<html>
  <head><meta charset="UTF-8"></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .node { fill: #f2f2f0; }
        .p-hd { fill: #f2f2f0; }
        .p-sd { fill: #4a4a48; }
        .p-mn { fill: #262624; }
        .p-in { fill: none; stroke: #f2f2f0; stroke-width: 2; }
        .face-paint { fill: #121211; }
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
          var OX = 380, W = 280, D = 190, H = 8;
          var YS = [1105, 1195, 1285, 1375];
          var NAMES = ["HTML", "DOM", "CSS + JS", "PAINT"];
          var AT = [C.flies - 0.25, C.reads - 0.05, C.css - 0.05, C.paints - 0.3];

          function rect(P, x0, z0, x1, z1) {
            return G.poly([P([x0, H, z0]), P([x1, H, z0]), P([x1, H, z1]), P([x0, H, z1])]);
          }
          function sheet(i) {
            var P = G.iso({ ox: OX, oy: YS[i], k: 1 });
            var g = el("g", {}, svg);
            G.wire(g, G.box(P, [-W / 2, 0, -D / 2], [W, H, D]), { fill: true });
            if (i === 0) {
              [[-110, 40, -62], [-86, 90, -30], [-86, 60, 2], [-86, 100, 34], [-110, 20, 66]].forEach(function (l) {
                var a = P([l[0], H, l[2]]), b = P([l[1], H, l[2]]);
                el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: "ln" }, g);
              });
            } else if (i === 1) {
              var N = [[0, -62], [-70, -6], [70, -6], [-100, 56], [-40, 56], [70, 56]];
              [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5]].forEach(function (e) {
                var a = P([N[e[0]][0], H, N[e[0]][1]]), b = P([N[e[1]][0], H, N[e[1]][1]]);
                el("path", { d: "M" + a[0] + " " + a[1] + "L" + b[0] + " " + b[1], class: "ln" }, g);
              });
              N.forEach(function (n) { var p = P([n[0], H, n[1]]); el("circle", { cx: p[0], cy: p[1], r: 7, class: "node" }, g); });
            } else if (i === 2) {
              [[-120, -78, 120, -48], [-120, -34, -56, 78], [-42, -34, 120, 78]].forEach(function (r) {
                el("path", { d: rect(P, r[0], r[1], r[2], r[3]), class: "ln" }, g);
              });
            } else {
              el("path", { d: rect(P, -120, -78, 120, -48), class: "p-hd" }, g);
              el("path", { d: rect(P, -120, -34, -56, 78), class: "p-sd" }, g);
              el("path", { d: rect(P, -42, -34, 120, 78), class: "p-mn" }, g);
              el("path", { d: rect(P, -24, -14, 100, 8), class: "p-in" }, g);
            }
            // label with a leader from the sheet's right corner
            var rc = P([W / 2, H, -D / 2]);
            var lead = el("path", { d: "M" + (rc[0] + 14) + " " + rc[1] + "H" + 690, class: "dash" }, svg);
            var t = el("text", { x: 704, y: rc[1] + 10, class: i === 3 ? "lab-fg" : "lab" }, svg);
            t.textContent = NAMES[i];
            return { g: g, lead: lead, t: t };
          }
          // draw bottom-up so upper sheets cover the ones below
          var sheets = [3, 2, 1, 0].map(sheet).reverse();
          sheets.forEach(function (s, i) {
            tl.fromTo(s.g, { opacity: 0, y: -40 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, AT[i]);
            tl.fromTo([s.lead, s.t], { opacity: 0 }, { opacity: 1, duration: 0.3 }, AT[i] + 0.15);
          });

          // the stack collapses into the painted page
          var col = C.paints;
          [0, 1, 2].forEach(function (i) {
            var dy = YS[3] - YS[i];
            tl.fromTo(sheets[i].g, { y: 0, opacity: 1 }, { y: dy, opacity: 0, duration: 0.32, ease: "power3.in", immediateRender: false }, col + (2 - i) * 0.04);
            tl.fromTo([sheets[i].lead, sheets[i].t], { opacity: 1 }, { opacity: 0.35, duration: 0.3, immediateRender: false }, col);
          });
          var done = G.pill(svg, 704, 1460, "ON SCREEN ✓", {});
          tl.fromTo(done, { opacity: 0, scale: 0.6, transformOrigin: "0% 50%" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.8)" }, col + 0.3);

          G.punches(tl, svg, [C.html, C.paints]);
          G.seam(tl, document.getElementById("__ID__-pw"), C, "pop");
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
