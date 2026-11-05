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
          // A valid signature means the bank's domain signed it, and nobody changed it on the way.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var seal = el("g", {}, svg);
          el("circle", { cx: 540, cy: 1140, r: 92, class: "card-fg" }, seal);
          K.txt(seal, 540, 1133, "VALID", "lab-fg mid");
          K.txt(seal, 540, 1168, "SIGNATURE", "lab mid sm");
          K.popIn(tl, seal, C.valid - 0.12);
          K.pop(tl, MA.verdict(svg, 290, 1300, "SIGNED BY bank.example", true), C.signed - 0.15);
          K.pop(tl, MA.verdict(svg, 290, 1390, "NOT CHANGED ON THE WAY", true), C.changed - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
