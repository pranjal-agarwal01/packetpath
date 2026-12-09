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
          // The cost: every write updates the index too, and it takes space.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var w = K.card(svg, 540, 1040, 240, 70, "WRITE", { lit: true, size: 28 });
          K.pop(tl, w, C.write - 0.15);
          var a1 = K.arrow(svg, [470, 1080], [300, 1160]);
          var a2 = K.arrow(svg, [610, 1080], [780, 1160]);
          var t = K.card(svg, 270, 1220, 260, 90, "TABLE", { size: 28 });
          var ix = K.card(svg, 810, 1220, 260, 90, "INDEX", { lit: true, size: 28 });
          K.reveal(tl, t, C.write);
          K.drawArrow(tl, a1, C.write, 0.3);
          K.drawArrow(tl, a2, C.updates - 0.05, 0.3);
          K.pop(tl, ix, C.index - 0.15);
          var m = el("g", {}, svg);
          K.txt(m, 200, 1410, "DISK", "lab-fg");
          K.meter(m, 340, 1400, 540, 0.7);
          K.pop(tl, m, C.space - 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
