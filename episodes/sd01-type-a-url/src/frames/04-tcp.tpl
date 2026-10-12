<!doctype html>
<html>
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .link { stroke: #f2f2f0; stroke-width: 4; stroke-linecap: round; fill: none; }
      </style>
      <div id="root" data-composition-id="__ID__" data-width="1080" data-height="1920">
        <div id="__ID__-pw" class="pw"><svg id="__ID__-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"></svg></div>
      </div>
      <script>
        /*__LIB__*/
        /*__CUES__*/
        (function () {
          // One picture: two machines say hello three times, then they are connected.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          function machine(x, label) {
            var P = G.iso({ ox: x, oy: 1100, k: 1 });
            var g = el("g", {}, svg);
            var body = el("g", {}, g);
            G.wire(body, G.box(P, [-50, 0, -50], [100, 92, 100]));
            el("text", { x: x, y: 1186, class: "lab-fg mid" }, g).textContent = label;
            return { g: g, body: body };
          }
          var a = machine(230, "BROWSER"), b = machine(850, "SERVER");
          tl.fromTo([a.g, b.g], { opacity: 0 }, { opacity: 1, duration: 0.45 }, 0.15);

          // "knocks on the door": one nudge
          tl.fromTo(a.body, { x: 0 }, { x: 16, duration: 0.15, ease: "power2.out" }, C.knocks);
          tl.fromTo(a.body, { x: 16 }, { x: 0, duration: 0.3, ease: "power2.inOut", immediateRender: false }, C.knocks + 0.15);

          // three messages, one at a time, each saying what it means
          var msgs = [
            ["SYN · Hello?", 230, 1268, 850, 1300, C.hello1],
            ["SYN-ACK · Hello!", 850, 1350, 230, 1382, C.hello2],
            ["ACK · Let's talk", 230, 1432, 850, 1464, C.great],
          ];
          msgs.forEach(function (m) {
            var x1 = m[1], y1 = m[2], x2 = m[3], y2 = m[4], ang = Math.atan2(y2 - y1, x2 - x1);
            var dx = x2 > x1 ? -8 : 8;
            var line = el("path", { d: "M" + x1 + " " + y1 + "L" + (x2 + dx) + " " + y2, class: "ln-fg" }, svg);
            var head = G.arrowHead(svg, x2 + dx, y2, ang);
            var bub = G.bubble(svg, 540, (y1 + y2) / 2 - 34, m[0], { align: "mid", tail: "mid", size: 26 });
            G.draw(tl, line, m[5] - 0.1, 0.45, "power1.inOut");
            tl.fromTo(head, { opacity: 0 }, { opacity: 1, duration: 0.1 }, m[5] + 0.33);
            tl.fromTo(bub, { opacity: 0 }, { opacity: 1, duration: 0.3, ease: "power2.out" }, m[5]);
          });

          // connected
          var link = el("path", { d: "M318 1062H762", class: "link" }, svg);
          G.draw(tl, link, C.talk, 0.45, "power2.out");

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
