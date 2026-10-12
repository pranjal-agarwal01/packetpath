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
        .key { stroke: #f2f2f0; stroke-width: 3.4; fill: none; stroke-linecap: round; stroke-linejoin: round; }
        .lock { stroke: #f2f2f0; stroke-width: 4; fill: #050505; stroke-linejoin: round; }
        .lock-k { fill: #f2f2f0; }
        .eye { stroke: #8c8c8a; stroke-width: 3; fill: none; stroke-linecap: round; }
        .eye-p { fill: #8c8c8a; }
        .strike { stroke: #f2f2f0; stroke-width: 4; stroke-linecap: round; }
        .snoop { font: 400 28px "Geist Mono", monospace; fill: #f2f2f0; }
        .idname { font: 600 44px "Geist", sans-serif; fill: #f2f2f0; letter-spacing: -0.01em; }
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
            G.wire(g, G.box(P, [-50, 0, -50], [100, 92, 100]));
            el("text", { x: x, y: 1196, class: "lab-fg mid" }, g).textContent = label;
            return g;
          }
          machine(250, "BROWSER");
          machine(830, "SERVER");
          el("path", { d: "M332 1072H748", class: "link" }, svg);
          var link2 = el("path", { d: "M332 1088H748", class: "link" }, svg);

          // "the internet is full of snoops": an eye on the line, and what it can read
          var eye = el("g", { transform: "translate(540 1150)" }, svg);
          el("path", { d: "M-34 0Q0 -26 34 0Q0 26 -34 0Z", class: "eye" }, eye);
          el("circle", { r: 9, class: "eye-p" }, eye);
          var strike = el("path", { d: "M-40 -26L40 26", class: "strike", opacity: 0 }, eye);
          var wire = el("path", { d: "M570 1166L700 1262", class: "dash" }, svg);
          var sc = el("g", {}, svg);
          el("rect", { x: 560, y: 1262, width: 400, height: 220, rx: 14, class: "card" }, sc);
          el("text", { x: 588, y: 1306, class: "lab" }, sc).textContent = "WHAT A SNOOP SEES";
          var plain = ["GET /inbox", "cookie: session=7f3a", "password=hunter2"];
          var junk = ["x9#qL!2v@k0*", "Zr%81t^Q&e7m", "j4@N0p!w#Ys3"];
          var rows = plain.map(function (t, i) {
            var r = el("text", { x: 588, y: 1356 + i * 42, class: "snoop" }, sc);
            r.textContent = t;
            return r;
          });
          tl.fromTo(eye, { opacity: 0, scale: 0.4, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.snoops - 0.1);
          G.draw(tl, wire, C.snoops + 0.1, 0.3);
          tl.fromTo(sc, { opacity: 0, x: 30 }, { opacity: 1, x: 0, duration: 0.4, ease: "power3.out" }, C.snoops + 0.2);

          // the scramble: each line flips through junk, deterministic per frame
          var S = { p: 0 };
          function scramble() {
            rows.forEach(function (r, i) {
              var k = Math.min(1, Math.max(0, S.p * 1.6 - i * 0.3));
              if (k <= 0) { r.textContent = plain[i]; return; }
              if (k >= 1) { r.textContent = junk[i]; return; }
              var n = Math.round(k * plain[i].length), out = "";
              for (var c = 0; c < plain[i].length; c++) out += c < n ? junk[i][c % junk[i].length] : plain[i][c];
              r.textContent = out;
            });
          }
          scramble();
          tl.fromTo(S, { p: 0 }, { p: 1, duration: 0.7, ease: "none", onUpdate: scramble, immediateRender: false }, C.encrypted - 0.2);
          tl.fromTo(strike, { opacity: 0 }, { opacity: 1, duration: 0.15, immediateRender: false }, C.encrypted);
          G.draw(tl, strike, C.encrypted, 0.2);

          // "ID card, a certificate": the server shows who it is
          var card = el("g", {}, svg);
          el("rect", { x: 120, y: 1262, width: 410, height: 220, rx: 14, class: "card-fg" }, card);
          el("text", { x: 148, y: 1306, class: "lab-fg" }, card).textContent = "CERTIFICATE";
          G.pill(card, 502, 1298, "ID CARD", { align: "end", outline: true, size: 22, h: 38, pad: 12 });
          el("text", { x: 148, y: 1372, class: "idname" }, card).textContent = "google.com";
          var sig = el("text", { x: 148, y: 1414, class: "mono" }, card);
          sig.setAttribute("style", "font-size:26px");
          sig.textContent = "signed by a trusted CA";
          var ok = G.pill(card, 148, 1450, "VALID ✓", {});
          tl.fromTo(card, { opacity: 0, x: 380, y: -140, scale: 0.35, svgOrigin: "830 1110" },
            { opacity: 1, x: 0, y: 0, scale: 1, duration: 0.55, ease: "power3.out" }, C.id - 0.15);
          tl.fromTo(ok, { opacity: 0, scale: 1.6, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.28, ease: "power3.in" }, C.certificate_e + 0.1);

          // "a secret key": two keys meet on the line and lock it
          function key() {
            var g = el("g", {}, svg);
            el("circle", { cx: -16, cy: 0, r: 12, class: "key" }, g);
            el("path", { d: "M-4 0H26M14 0V9M22 0V8", class: "key" }, g);
            return g;
          }
          var kA = key(), kB = key();
          tl.fromTo(kA, { opacity: 0, x: 250, y: 1016 }, { opacity: 1, x: 250, y: 1016, duration: 0.15 }, C.both - 0.1);
          tl.fromTo(kB, { opacity: 0, x: 830, y: 1016, rotation: 180, svgOrigin: "0 0" }, { opacity: 1, x: 830, y: 1016, rotation: 180, duration: 0.15 }, C.both - 0.1);
          var travel = Math.max(0.35, C.key - C.both - 0.1);
          tl.fromTo(kA, { x: 250, y: 1016 }, { x: 512, y: 1040, duration: travel, ease: "power2.inOut", immediateRender: false }, C.both + 0.05);
          tl.fromTo(kB, { x: 830, y: 1016 }, { x: 568, y: 1040, duration: travel, ease: "power2.inOut", immediateRender: false }, C.both + 0.05);
          tl.fromTo([kA, kB], { opacity: 1 }, { opacity: 0, duration: 0.12, immediateRender: false }, C.key);
          var lock = el("g", {}, svg);
          el("path", { d: "M522 1062V1042a18 18 0 0 1 36 0V1062", class: "key" }, lock);
          el("rect", { x: 508, y: 1060, width: 64, height: 48, rx: 8, class: "lock" }, lock);
          el("circle", { cx: 540, cy: 1082, r: 5, class: "lock-k" }, lock);
          tl.fromTo(lock, { opacity: 0, scale: 0.3, svgOrigin: "540 1082" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2.4)" }, C.key - 0.05);
          G.draw(tl, link2, C.key, 0.3, "power2.out");

          G.punches(tl, svg, [C.tls, C.key, C.encrypted]);
          G.seam(tl, document.getElementById("__ID__-pw"), C, "pop");
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
