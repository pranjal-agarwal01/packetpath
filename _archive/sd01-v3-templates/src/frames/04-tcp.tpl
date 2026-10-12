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
        .knock { stroke: #f2f2f0; stroke-width: 3; fill: none; stroke-linecap: round; }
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

          function machine(x, label) {
            var P = G.iso({ ox: x, oy: 1110, k: 1 });
            var g = el("g", {}, svg);
            var body = el("g", {}, g);
            G.wire(body, G.box(P, [-50, 0, -50], [100, 92, 100]));
            el("text", { x: x, y: 1196, class: "lab-fg mid" }, g).textContent = label;
            return { g: g, body: body };
          }
          var a = machine(250, "BROWSER"), b = machine(830, "SERVER");
          tl.fromTo(a.g, { opacity: 0, x: -40 }, { opacity: 1, x: 0, duration: 0.4, ease: "power3.out" }, 0.1);
          tl.fromTo(b.g, { opacity: 0, x: 40 }, { opacity: 1, x: 0, duration: 0.4, ease: "power3.out" }, 0.18);

          // "knocks on that server's door": the browser leans in twice, the server rings
          [0, 0.22].forEach(function (d, i) {
            tl.fromTo(a.body, { x: 0 }, { x: 22, duration: 0.09, ease: "power2.out", immediateRender: i === 0 }, C.knocks + d);
            tl.fromTo(a.body, { x: 22 }, { x: 0, duration: 0.13, ease: "power2.in", immediateRender: false }, C.knocks + d + 0.09);
          });
          var waves = el("g", {}, svg);
          [0, 1, 2].forEach(function (i) {
            var r = 22 + i * 16;
            el("path", { d: "M" + (742 - i * 14) + " " + (1060 - r * 0.5) + "q" + (-r * 0.45) + " " + (r * 0.5) + " 0 " + r, class: "knock" }, waves);
          });
          tl.fromTo(waves, { opacity: 0, x: 10 }, { opacity: 1, x: 0, duration: 0.15 }, C.knocks + 0.08);
          tl.fromTo(waves, { opacity: 1 }, { opacity: 0, duration: 0.3, immediateRender: false }, C.door + 0.3);

          // lifelines
          var la = el("path", { d: "M250 1222V1520", class: "dash" }, svg);
          var lb = el("path", { d: "M830 1222V1520", class: "dash" }, svg);
          G.draw(tl, la, C.hello1 - 0.45, 0.4);
          G.draw(tl, lb, C.hello1 - 0.35, 0.4);

          // the handshake: each message rides its arrow with what it means in plain words
          var msgs = [
            ["SYN · Hello?", 250, 1268, 830, 1300, C.hello1],
            ["SYN-ACK · Hello!", 830, 1372, 250, 1404, C.hello2],
            ["ACK · Great, let's talk", 250, 1476, 830, 1508, C.great],
          ];
          msgs.forEach(function (m) {
            var x1 = m[1], y1 = m[2], x2 = m[3], y2 = m[4], ang = Math.atan2(y2 - y1, x2 - x1);
            var dx = x2 > x1 ? -8 : 8;
            var line = el("path", { d: "M" + x1 + " " + y1 + "L" + (x2 + dx) + " " + y2, class: "ln-fg" }, svg);
            var head = G.arrowHead(svg, x2 + dx, y2, ang);
            var bub = G.bubble(svg, 540, (y1 + y2) / 2 - 40, m[0], { align: "mid", tail: "mid", size: 28 });
            G.draw(tl, line, m[5] - 0.08, 0.32, "power2.out");
            tl.fromTo(head, { opacity: 0 }, { opacity: 1, duration: 0.08 }, m[5] + 0.2);
            tl.fromTo(bub, { opacity: 0, scale: 0.5, transformOrigin: "50% 100%" }, { opacity: 1, scale: 1, duration: 0.32, ease: "back.out(2.2)" }, m[5]);
          });

          // connected
          var link = el("path", { d: "M332 1072H748", class: "link" }, svg);
          var tag = G.pill(svg, 540, 1072, "CONNECTED", { align: "mid" });
          G.draw(tl, link, C.talk - 0.1, 0.3, "power2.out");
          tl.fromTo(tag, { opacity: 0, scale: 0.5, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.talk + 0.1);

          G.punches(tl, svg, [C.tcp, C.great]);
          G.seam(tl, document.getElementById("__ID__-pw"), C, "right");
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
