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
          // But there's a ceiling, and it's still one machine that can fail.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.server(svg, 540, 1225, 170);
          var ceil = el("g", {}, svg);
          el("path", { d: "M180 1070H900", class: "k-strike" }, ceil);
          K.txt(ceil, 540, 1045, "CEILING: THE BIGGEST MACHINE YOU CAN BUY", "lab-fg mid sm");
          K.reveal(tl, ceil, C.ceiling - 0.15);
          var x = el("g", {}, svg);
          K.cross(x, 700, 1320, 28);
          K.txt(x, 540, 1460, "ONE MACHINE, ONE FAILURE", "lab-fg mid");
          K.pop(tl, x, C.machine - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
