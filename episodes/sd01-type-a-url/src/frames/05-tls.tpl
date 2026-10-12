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
        .key { stroke: #f2f2f0; stroke-width: 4; fill: none; stroke-linecap: round; stroke-linejoin: round; }
        .lock { stroke: #f2f2f0; stroke-width: 4.5; fill: #050505; stroke-linejoin: round; }
        .lock-k { fill: #f2f2f0; }
        .snoop { font: 400 34px "Geist Mono", monospace; fill: #f2f2f0; }
      </style>
      <div id="root" data-composition-id="__ID__" data-width="1080" data-height="1920">
        <div id="__ID__-pw" class="pw"><svg id="__ID__-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"></svg></div>
      </div>
      <script>
        /*__LIB__*/
        /*__CUES__*/
        (function () {
          // One picture: the line between the two machines gets a lock, and what a snoop can
          // read turns into noise.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          function machine(x, label) {
            var P = G.iso({ ox: x, oy: 1100, k: 1 });
            var g = el("g", {}, svg);
            G.wire(g, G.box(P, [-50, 0, -50], [100, 92, 100]));
            el("text", { x: x, y: 1186, class: "lab-fg mid" }, g).textContent = label;
            return g;
          }
          machine(230, "BROWSER");
          machine(850, "SERVER");
          el("path", { d: "M318 1062H762", class: "link" }, svg);

          // the lock closes on the line
          var lock = el("g", {}, svg);
          el("path", { d: "M522 1046V1026a18 18 0 0 1 36 0V1046", class: "key" }, lock);
          el("rect", { x: 504, y: 1044, width: 72, height: 54, rx: 9, class: "lock" }, lock);
          el("circle", { cx: 540, cy: 1070, r: 6, class: "lock-k" }, lock);
          tl.fromTo(lock, { opacity: 0, y: -30 }, { opacity: 1, y: 0, duration: 0.5, ease: "power2.out" }, C.locks - 0.1);

          // what someone listening in can read
          var card = el("g", {}, svg);
          el("rect", { x: 200, y: 1262, width: 680, height: 200, rx: 16, class: "card" }, card);
          el("text", { x: 236, y: 1314, class: "lab" }, card).textContent = "WHAT A SNOOP SEES";
          var plain = ["GET /inbox", "password=hunter2"];
          var junk = ["x9#qL!2v@k0", "Zr%81t^Q&e7m*j4@N"];
          var rows = plain.map(function (t, i) {
            var r = el("text", { x: 236, y: 1376 + i * 48, class: "snoop" }, card);
            r.textContent = t;
            return r;
          });
          tl.fromTo(card, { opacity: 0 }, { opacity: 1, duration: 0.45 }, 0.35);
          var S = { p: 0 };
          function scramble() {
            rows.forEach(function (r, i) {
              var k = Math.min(1, Math.max(0, S.p * 1.5 - i * 0.25));
              var n = Math.round(k * plain[i].length), out = "";
              for (var c = 0; c < plain[i].length; c++) out += c < n ? junk[i][c % junk[i].length] : plain[i][c];
              r.textContent = out;
            });
          }
          scramble();
          tl.fromTo(S, { p: 0 }, { p: 1, duration: 0.9, ease: "power1.inOut", onUpdate: scramble, immediateRender: false }, C.nobody - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
