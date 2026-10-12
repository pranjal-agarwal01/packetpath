<!DOCTYPE html>
<html>
  <head><meta charset="UTF-8"></head>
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
        <div id="__ID__-pw" class="pw"><svg id="__ID__-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg" /></div>
      </div>
      <script>
        /*__LIB__*/
        /*__CUES__*/
        (function () {
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });
          var wires = el("g", {}, svg);

          function thing(x, y, size, hi) {
            var P = G.iso({ ox: x, oy: y, k: 1 });
            var g = el("g", hi ? { class: "hi", opacity: 0 } : {}, svg);
            G.wire(g, G.box(P, [-size[0] / 2, 0, -size[2] / 2], size));
            return g;
          }
          // rows: load balancer, three servers, cache + database
          var lb = thing(540, 1090, [220, 24, 90]), lbH = thing(540, 1090, [220, 24, 90], true);
          var apps = [330, 540, 750].map(function (x) { return thing(x, 1290, [70, 64, 70]); });
          var appH = thing(540, 1290, [70, 64, 70], true);
          var cache = thing(430, 1455, [70, 56, 70]), cacheH = thing(430, 1455, [70, 56, 70], true);

          function cylinder(cx, top, h, rx, ry, hi) {
            var g = el("g", hi ? { class: "hi", opacity: 0 } : {}, svg);
            el("path", { d: "M" + (cx - rx) + " " + (top + h) + "A" + rx + " " + ry + " 0 0 1 " + (cx + rx) + " " + (top + h), class: "cyl-back" }, g);
            el("path", { d: "M" + (cx - rx) + " " + top + "V" + (top + h) + "A" + rx + " " + ry + " 0 0 0 " + (cx + rx) + " " + (top + h) + "V" + top, class: "cyl" }, g);
            el("ellipse", { cx: cx, cy: top, rx: rx, ry: ry, class: "cyl" }, g);
            return g;
          }
          var db = cylinder(650, 1392, 66, 44, 20), dbH = cylinder(650, 1392, 66, 44, 20, true);

          var l1 = el("text", { x: 110, y: 1100, class: "lab" }, svg); l1.textContent = "LOAD BALANCER";
          var l2 = el("text", { x: 110, y: 1270, class: "lab" }, svg); l2.textContent = "SERVERS";
          var l3 = el("text", { x: 430, y: 1508, class: "lab mid" }, svg); l3.textContent = "CACHE";
          var l4 = el("text", { x: 650, y: 1508, class: "lab mid" }, svg); l4.textContent = "DB";

          // fan-out wires from the balancer to each server
          var fan = [330, 540, 750].map(function (x) {
            return el("path", { d: "M540 1150L" + x + " 1200", class: "dash" }, wires);
          });
          var pick = el("path", { d: "M540 1150L540 1200", class: "ln-fg" }, wires);
          var toCache = el("path", { d: "M528 1316L452 1372", class: "dash" }, wires);
          var toDb = el("path", { d: "M552 1316L628 1372", class: "dash" }, wires);

          // incoming request pill, later the response
          var get = G.pill(svg, 720, 1000, "GET /", {});
          var ok = G.pill(svg, 720, 1000, "200 OK", {});
          var mime = el("text", { x: 722, y: 1062, class: "mono" }, svg); mime.textContent = "text/html";

          tl.fromTo(get, { opacity: 0, y: -16 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, 0.1);
          tl.fromTo([lb, l1], { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, Math.max(0.15, C.load - 0.25));
          tl.fromTo(lbH, { opacity: 0 }, { opacity: 1, duration: 0.25 }, C.load);
          apps.forEach(function (a, i) {
            tl.fromTo(a, { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, C.load + 0.2 + i * 0.08);
            G.draw(tl, fan[i], C.load + 0.35 + i * 0.06, 0.3);
          });
          tl.fromTo(l2, { opacity: 0 }, { opacity: 1, duration: 0.3 }, C.load + 0.3);
          G.draw(tl, pick, C.server - 0.1, 0.3, "power2.out");
          tl.fromTo(appH, { opacity: 0 }, { opacity: 1, duration: 0.25 }, C.server);
          tl.fromTo(lbH, { opacity: 1 }, { opacity: 0, duration: 0.3, immediateRender: false }, C.server + 0.2);
          tl.fromTo(apps[1], { scale: 1, svgOrigin: "540 1260" }, { scale: 1.08, duration: 0.15, ease: "power2.out", immediateRender: false }, C.builds);
          tl.fromTo(apps[1], { scale: 1.08, svgOrigin: "540 1260" }, { scale: 1, duration: 0.35, ease: "power2.out", immediateRender: false }, C.builds + 0.15);

          tl.fromTo([cache, db, l3, l4], { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, C.builds + 0.1);
          G.draw(tl, toCache, C.cache - 0.1, 0.3);
          tl.fromTo(cacheH, { opacity: 0 }, { opacity: 1, duration: 0.2 }, C.cache + 0.1);
          G.draw(tl, toDb, C.database - 0.1, 0.3);
          tl.fromTo(dbH, { opacity: 0 }, { opacity: 1, duration: 0.2 }, C.database + 0.1);

          // the page goes back up as 200 OK
          tl.fromTo(get, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, C.database_e + 0.02);
          tl.fromTo(ok, { opacity: 0, scale: 0.6, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.8)" }, C.database_e + 0.24);
          tl.fromTo(mime, { opacity: 0 }, { opacity: 1, duration: 0.3 }, C.database_e + 0.3);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
