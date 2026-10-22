<!doctype html>
<html>
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .ct { font: 600 40px "Geist Mono", monospace; fill: #f2f2f0; text-anchor: middle; letter-spacing: 0.02em; }
        .cs { font: 500 24px "Geist Mono", monospace; fill: #8c8c8a; text-anchor: middle; letter-spacing: 0.08em; }
      </style>
      <div id="root" data-composition-id="__ID__" data-width="1080" data-height="1920">
        <div id="__ID__-pw" class="pw"><svg id="__ID__-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"></svg></div>
      </div>
      <script>
        /*__LIB__*/
        /*__SCENE__*/
        /*__CUES__*/
        (function () {
          // Live call: a late packet is useless, so UDP. A file or a web page needs every byte: TCP.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          function card(x, title, sub, answer) {
            var g = el("g", {}, svg);
            el("rect", { x: x, y: 1090, width: 380, height: 330, rx: 14, class: "card" }, g);
            el("text", { x: x + 190, y: 1180, class: "ct" }, g).textContent = title;
            el("text", { x: x + 190, y: 1228, class: "cs" }, g).textContent = sub;
            var a = G.pill(g, x + 190, 1330, answer, { align: "mid", size: 44, h: 76, pad: 26 });
            return { g: g, a: a };
          }
          var L = card(130, "LIVE CALL", "LATE = USELESS", "UDP");
          var R = card(570, "FILE / PAGE", "EVERY BYTE MATTERS", "TCP");
          TU.pop(tl, L.g, C.live - 0.15);
          tl.fromTo(L.a, { opacity: 0, scale: 0.6, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }, C.udp - 0.1);
          TU.pop(tl, R.g, C.file - 0.15);
          tl.fromTo(R.a, { opacity: 0, scale: 0.6, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }, C.tcp - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
