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
          // So use encryption when you need the data back, like messages or files you'll open later.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.lock(svg, 540, 1060, 1);
          K.txt(svg, 540, 1140, "ENCRYPT WHEN YOU NEED IT BACK", "lab-fg mid");
          var m = el("g", {}, svg);
          K.envelope(m, 330, 1300, 170, true);
          K.txt(m, 330, 1420, "MESSAGES", "lab-fg mid sm");
          K.pop(tl, m, C.messages - 0.2);
          var f = el("g", {}, svg);
          K.page(f, 750, 1300, { lit: true });
          K.txt(f, 750, 1420, "FILES", "lab-fg mid sm");
          K.pop(tl, f, C.files - 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
