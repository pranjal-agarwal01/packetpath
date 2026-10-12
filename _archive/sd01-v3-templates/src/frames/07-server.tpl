<!doctype html>
<html>
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .cyl { stroke: #9a9a98; stroke-width: 2.4; fill: none; }
        .cyl-back { stroke: #3c3c3a; stroke-width: 1.8; fill: none; }
        .hi .cyl { stroke: #f2f2f0; stroke-width: 3; }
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
          var wires = el("g", {}, svg);

          function thing(P, at, size, hi) {
            var g = el("g", hi ? { class: "hi", opacity: 0 } : {}, svg);
            G.wire(g, G.box(P, at, size), { fill: true });
            return g;
          }
          // load balancer
          var PL = G.iso({ ox: 540, oy: 1060, k: 1 });
          var lb = thing(PL, [-110, 0, -45], [220, 24, 90]), lbH = thing(PL, [-110, 0, -45], [220, 24, 90], true);
          var l1 = el("text", { x: 110, y: 1062, class: "lab" }, svg); l1.textContent = "LOAD BALANCER";

          // many servers: a 3 x 3 grid on one floor, drawn back to front
          var PG = G.iso({ ox: 540, oy: 1262, k: 1 });
          var cells = [];
          for (var gx = -1; gx <= 1; gx++) for (var gz = -1; gz <= 1; gz++) cells.push([gx * 84, gz * 84]);
          cells.sort(function (p, q) { return (0.565 * p[0] + 0.825 * p[1]) - (0.565 * q[0] + 0.825 * q[1]); });
          var grid = cells.map(function (c) { return thing(PG, [c[0] - 20, 0, c[1] - 20], [40, 40, 40]); });
          var pickCell = [84, 84];
          var pickH = thing(PG, [pickCell[0] - 20, 0, pickCell[1] - 20], [40, 40, 40], true);
          var pp = PG([pickCell[0], 40, pickCell[1]]), pb = PG([pickCell[0], 0, pickCell[1] + 20]);
          var l2 = el("text", { x: 110, y: 1262, class: "lab" }, svg); l2.textContent = "MANY SERVERS";

          // cache + database under the picked server
          var PC = G.iso({ ox: 450, oy: 1452, k: 1 });
          var cache = thing(PC, [-34, 0, -34], [68, 54, 68]), cacheH = thing(PC, [-34, 0, -34], [68, 54, 68], true);
          function cylinder(cx, top, h, rx, ry, hi) {
            var g = el("g", hi ? { class: "hi", opacity: 0 } : {}, svg);
            el("path", { d: "M" + (cx - rx) + " " + (top + h) + "A" + rx + " " + ry + " 0 0 1 " + (cx + rx) + " " + (top + h), class: "cyl-back" }, g);
            el("path", { d: "M" + (cx - rx) + " " + top + "V" + (top + h) + "A" + rx + " " + ry + " 0 0 0 " + (cx + rx) + " " + (top + h) + "V" + top, class: "cyl" }, g);
            el("ellipse", { cx: cx, cy: top, rx: rx, ry: ry, class: "cyl" }, g);
            return g;
          }
          var db = cylinder(690, 1396, 62, 44, 18), dbH = cylinder(690, 1396, 62, 44, 18, true);
          var l3 = el("text", { x: 450, y: 1512, class: "lab mid" }, svg); l3.textContent = "CACHE";
          var l4 = el("text", { x: 690, y: 1512, class: "lab mid" }, svg); l4.textContent = "DATABASE";

          var route = el("path", { d: "M540 1118L" + pp[0].toFixed(1) + " " + (pp[1] - 4).toFixed(1), class: "ln-fg" }, wires);
          var toCache = el("path", { d: "M" + pb[0].toFixed(1) + " " + pb[1].toFixed(1) + "L470 1388", class: "dash" }, wires);
          var toDb = el("path", { d: "M" + pb[0].toFixed(1) + " " + pb[1].toFixed(1) + "L668 1384", class: "dash" }, wires);

          var get = G.pill(svg, 720, 1000, "GET /", {});
          var ok = G.pill(svg, 720, 1000, "200 OK ✓", {});

          tl.fromTo(get, { opacity: 0, y: -16 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, 0.08);
          tl.fromTo([lb, l1], { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, 0.12);
          tl.fromTo(lbH, { opacity: 0 }, { opacity: 1, duration: 0.2 }, C.load);
          grid.forEach(function (g, i) {
            tl.fromTo(g, { opacity: 0, y: 26 }, { opacity: 1, y: 0, duration: 0.32, ease: "back.out(1.8)" }, C.servers - 0.3 + i * 0.035);
          });
          tl.fromTo(l2, { opacity: 0 }, { opacity: 1, duration: 0.25 }, C.servers - 0.1);
          G.draw(tl, route, C.servers + 0.15, 0.25, "power2.out");
          tl.fromTo(pickH, { opacity: 0 }, { opacity: 1, duration: 0.15 }, C.servers + 0.35);
          tl.fromTo(lbH, { opacity: 1 }, { opacity: 0, duration: 0.25, immediateRender: false }, C.servers + 0.4);
          tl.fromTo(grid, { opacity: 1 }, { opacity: 0.4, duration: 0.3, immediateRender: false }, C.builds);

          tl.fromTo([cache, db, l3, l4], { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out", stagger: 0.05 }, C.grabbing - 0.2);
          G.draw(tl, toCache, C.cache - 0.1, 0.25);
          tl.fromTo(cacheH, { opacity: 0 }, { opacity: 1, duration: 0.15 }, C.cache + 0.1);
          G.draw(tl, toDb, C.database - 0.1, 0.25);
          tl.fromTo(dbH, { opacity: 0 }, { opacity: 1, duration: 0.15 }, C.database + 0.1);

          tl.fromTo(get, { opacity: 1 }, { opacity: 0, duration: 0.15, immediateRender: false }, C.database_e);
          tl.fromTo(ok, { opacity: 0, scale: 0.5, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.database_e + 0.12);

          G.punches(tl, svg, [C.servers, C.database]);
          G.seam(tl, document.getElementById("__ID__-pw"), C, "right");
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
