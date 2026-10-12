<!DOCTYPE html>
<html>
  <head><meta charset="UTF-8"></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .msg { font: 600 32px "Geist Mono", monospace; fill: #f2f2f0; letter-spacing: 0.06em; text-anchor: middle; }
        .link { stroke: #f2f2f0; stroke-width: 4; stroke-linecap: round; fill: none; }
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

          function machine(x, label) {
            var P = G.iso({ ox: x, oy: 1120, k: 1 });
            var g = el("g", {}, svg);
            G.wire(g, G.box(P, [-50, 0, -50], [100, 92, 100]));
            var t = el("text", { x: x, y: 1206, class: "lab-fg mid" }, g);
            t.textContent = label;
            return g;
          }
          var a = machine(250, "BROWSER"), b = machine(830, "SERVER");
          tl.fromTo(a, { opacity: 0, x: -30 }, { opacity: 1, x: 0, duration: 0.45, ease: "power3.out" }, 0.15);
          tl.fromTo(b, { opacity: 0, x: 30 }, { opacity: 1, x: 0, duration: 0.45, ease: "power3.out" }, 0.25);

          // lifelines under each machine
          var la = el("path", { d: "M250 1258V1490", class: "dash" }, svg);
          var lb = el("path", { d: "M830 1258V1490", class: "dash" }, svg);
          G.draw(tl, la, C.handshake - 0.2, 0.5);
          G.draw(tl, lb, C.handshake - 0.1, 0.5);

          // the three messages, one per spoken word
          var msgs = [["SYN", 250, 1290, 830, 1336, C.syn], ["SYN-ACK", 830, 1366, 250, 1412, C.synack], ["ACK", 250, 1442, 830, 1488, C.ack]];
          msgs.forEach(function (m) {
            var x1 = m[1], y1 = m[2], x2 = m[3], y2 = m[4], ang = Math.atan2(y2 - y1, x2 - x1);
            var dx = x2 > x1 ? -8 : 8;
            var line = el("path", { d: "M" + x1 + " " + y1 + "L" + (x2 + dx) + " " + y2, class: "ln-fg" }, svg);
            var head = G.arrowHead(svg, x2 + dx, y2, ang);
            var mx = (x1 + x2) / 2, my = (y1 + y2) / 2 - 16;
            var txt = el("text", { x: mx, y: my, class: "msg", transform: "rotate(" + (ang * 180 / Math.PI + (x2 < x1 ? 180 : 0)).toFixed(2) + " " + mx + " " + my + ")" }, svg);
            txt.textContent = m[0];
            G.draw(tl, line, m[5] - 0.05, 0.35, "power2.out");
            tl.fromTo(head, { opacity: 0 }, { opacity: 1, duration: 0.1 }, m[5] + 0.27);
            tl.fromTo(txt, { opacity: 0 }, { opacity: 1, duration: 0.25 }, m[5]);
          });

          // connected: a solid link joins the two machines
          var link = el("path", { d: "M340 1094H740", class: "link" }, svg);
          var tag = G.pill(svg, 540, 1094, "CONNECTED", { align: "mid" });
          G.draw(tl, link, C.ack + 0.1, 0.35, "power2.out");
          tl.fromTo(tag, { opacity: 0, scale: 0.6, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.8)" }, C.ack + 0.28);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
