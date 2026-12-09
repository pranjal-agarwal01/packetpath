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
          // It compresses just those into one packfile, and sends it.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var two = GP.objs(svg, 220, 1110, [true, true]);
          K.pop(tl, two, C.compresses - 0.3);
          var pk = el("g", {}, svg);
          K.card(pk, 480, 1150, 170, 150, null, { lit: true });
          el("path", { d: "M420 1110H540M420 1150H540M420 1190H510", class: "ln" }, pk);
          K.txt(pk, 480, 1280, "PACKFILE", "lab-fg mid");
          K.pop(tl, pk, C.packfile - 0.2);
          K.fade(tl, two, C.packfile - 0.1, 1, 0.3, 0.3);
          K.cloud(svg, 870, 1150, "SERVER", 0.8);
          var a = K.arrow(svg, [590, 1150], [760, 1150]);
          K.drawArrow(tl, a, C.sends - 0.15, 0.4);
          K.reveal(tl, K.txt(svg, 540, 1420, "ONLY WHAT IS MISSING", "lab mid sm"), C.packfile + 0.3);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
