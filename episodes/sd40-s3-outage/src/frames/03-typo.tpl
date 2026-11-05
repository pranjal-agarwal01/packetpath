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
          // One input was typed wrong, and far more servers were removed than intended.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var inp = el("g", {}, svg);
          K.card(inp, 540, 1080, 380, 80, null, { lit: true });
          K.txt(inp, 540, 1091, "INPUT", "lab-fg mid");
          var x = K.cross(svg, 760, 1080, 22);
          K.popIn(tl, x, C.wrong - 0.12);
          var row = S3.rack(svg, 165, 1270, 12, 68);
          var gone = el("g", {}, svg);
          row.slice(0, 9).forEach(function (r) { gone.appendChild(r); });
          K.fade(tl, gone, C.far - 0.1, 1, 0.18, 0.5);
          var brk = el("g", {}, svg);
          el("path", { d: "M133 1330V1346H743V1330", class: "ln-fg" }, brk);
          K.txt(brk, 438, 1392, "FAR MORE THAN INTENDED", "lab-fg mid");
          K.pop(tl, brk, C.removed - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
