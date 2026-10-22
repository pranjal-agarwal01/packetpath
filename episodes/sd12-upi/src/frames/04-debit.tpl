<!doctype html>
<html>
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
      </style>
      <div id="root" data-composition-id="__ID__" data-width="1080" data-height="1920">
        <div id="__ID__-pw" class="pw"><svg id="__ID__-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"></svg></div>
      </div>
      <script>
        /*__LIB__*/
        /*__SCENE__*/
        /*__CUES__*/
        (function () {
          // Your PIN goes, encrypted, to your own bank, which checks it and debits you.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), mov = el("g", {}, svg);
          UP.seg(lines, [262, 1256], [770, 1256], "ln-dim");
          UP.phone(top, 190, 1256, "YOU");
          var bk = UP.bank(top, 850, 1316, "YOUR BANK");
          var pn = UP.pin(mov, 0, 0);
          tl.fromTo(pn, { x: 420, y: 1160, opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: true }, C.pin - 0.2);
          tl.fromTo(pn, { x: 420, y: 1160 }, { x: 640, y: 1160, duration: 0.8, ease: "power1.inOut", immediateRender: false }, C.goes);
          var enc = G.pill(svg, 420, 1086, "ENCRYPTED", { align: "mid", size: 24, outline: true, h: 42 });
          UP.pop(tl, enc, C.encrypted - 0.1);
          var ok = UP.tick(svg, 930, 1176);
          UP.popTick(tl, ok, C.checks - 0.05);
          var deb = G.pill(svg, 850, 1440, "− INR 500", { align: "mid", size: 30 });
          UP.pop(tl, deb, C.debits - 0.05);
          UP.txt(svg, 850, 1494, "EXAMPLE", "lab", { mid: true, size: 22 }).setAttribute("opacity", 0.8);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
