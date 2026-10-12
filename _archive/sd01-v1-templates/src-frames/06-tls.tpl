<!DOCTYPE html>
<html>
  <head><meta charset="UTF-8"></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .link { stroke: #f2f2f0; stroke-width: 4; stroke-linecap: round; fill: none; }
        .key { stroke: #f2f2f0; stroke-width: 3.4; fill: none; stroke-linecap: round; stroke-linejoin: round; }
        .lock { stroke: #f2f2f0; stroke-width: 4; fill: #050505; stroke-linejoin: round; }
        .lock-k { fill: #f2f2f0; }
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

          // same two machines and link as the handshake (callback)
          function machine(x, label) {
            var P = G.iso({ ox: x, oy: 1120, k: 1 });
            var g = el("g", {}, svg);
            G.wire(g, G.box(P, [-50, 0, -50], [100, 92, 100]));
            el("text", { x: x, y: 1206, class: "lab-fg mid" }, g).textContent = label;
            return g;
          }
          machine(250, "BROWSER");
          machine(830, "SERVER");
          var link = el("path", { d: "M340 1094H740", class: "link" }, svg);
          var link2 = el("path", { d: "M340 1110H740", class: "link" }, svg);

          // the certificate rises from the server
          var card = el("g", {}, svg);
          el("rect", { x: 300, y: 1262, width: 480, height: 214, rx: 14, class: "card-fg" }, card);
          el("text", { x: 328, y: 1310, class: "lab-fg" }, card).textContent = "CERTIFICATE";
          el("path", { d: "M328 1328H752", class: "ln-dim" }, card);
          el("text", { x: 328, y: 1378, class: "mono" }, card).textContent = "subject  google.com";
          el("text", { x: 328, y: 1428, class: "mono" }, card).textContent = "issuer   trusted CA";
          var stamp = G.pill(card, 752, 1302, "VALID ✓", { align: "end" });
          tl.fromTo(card, { opacity: 0, x: 200, y: -150, scale: 0.4, svgOrigin: "830 1120" },
            { opacity: 1, x: 0, y: 0, scale: 1, duration: 0.6, ease: "power3.out" }, C.certificate - 0.2);
          tl.fromTo(stamp, { opacity: 0, scale: 1.6, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.3, ease: "power3.in" }, C.certificate_e + 0.15);

          // two keys meet in the middle and become a lock; the link doubles
          function key(parent) {
            var g = el("g", {}, parent);
            el("circle", { cx: -16, cy: 0, r: 12, class: "key" }, g);
            el("path", { d: "M-4 0H26M14 0V9M22 0V8", class: "key" }, g);
            return g;
          }
          var kA = key(svg), kB = key(svg);
          tl.fromTo(kA, { opacity: 0, x: 250, y: 1020 }, { opacity: 1, x: 250, y: 1020, duration: 0.2 }, C.certificate_e + 0.3);
          tl.fromTo(kB, { opacity: 0, x: 830, y: 1020, rotation: 180, svgOrigin: "0 0" }, { opacity: 1, x: 830, y: 1020, rotation: 180, duration: 0.2 }, C.certificate_e + 0.3);
          tl.fromTo(kA, { x: 250, y: 1020 }, { x: 512, y: 1060, duration: Math.max(0.4, C.keys - C.both - 0.1), ease: "power2.inOut", immediateRender: false }, C.both + 0.05);
          tl.fromTo(kB, { x: 830, y: 1020 }, { x: 568, y: 1060, duration: Math.max(0.4, C.keys - C.both - 0.1), ease: "power2.inOut", immediateRender: false }, C.both + 0.05);
          tl.fromTo([kA, kB], { opacity: 1 }, { opacity: 0, duration: 0.15, immediateRender: false }, C.keys);

          var lock = el("g", {}, svg);
          el("path", { d: "M522 1080V1060a18 18 0 0 1 36 0V1080", class: "key" }, lock);
          el("rect", { x: 508, y: 1078, width: 64, height: 48, rx: 8, class: "lock" }, lock);
          el("circle", { cx: 540, cy: 1100, r: 5, class: "lock-k" }, lock);
          tl.fromTo(lock, { opacity: 0, scale: 0.4, svgOrigin: "540 1100" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }, C.keys - 0.05);
          G.draw(tl, link2, C.keys, 0.35, "power2.out");
          var enc = el("text", { x: 540, y: 1176, class: "lab-fg mid" }, svg);
          enc.textContent = "ENCRYPTED";
          tl.fromTo(enc, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, C.keys + 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
