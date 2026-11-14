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
          // But it stays valid until it expires, so keep it short. And it's signed, not encrypted.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var ax = el("g", {}, svg);
          el("path", { d: "M180 1110H900", class: "bar-t" }, ax);
          var valid = el("path", { d: "M180 1110H720", class: "bar-f" }, svg);
          G.draw(tl, valid, K.at(C.valid - 0.2), 0.9);
          K.txt(svg, 180, 1070, "ISSUED", "lab");
          K.txt(svg, 720, 1070, "EXPIRES", "lab-fg mid");
          K.pop(tl, G.pill(svg, 540, 1200, "KEEP IT SHORT", { align: "mid", size: 28, h: 50 }), C.short - 0.15);
          var rd = K.sheet(svg, 230, 1290, 620, [{ t: "sub: user 4821   ← READABLE", c: "k-code" }], { lh: 52 });
          K.pop(tl, rd, C.signed - 0.15);
          K.pop(tl, K.txt(svg, 540, 1460, "SIGNED, NOT ENCRYPTED", "lab-fg mid"), C.encrypted - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
