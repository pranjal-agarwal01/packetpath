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
          // A common path: scale up first, then out when one box isn't enough.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var a = el("g", {}, svg);
          K.server(a, 170, 1180, 70);
          K.txt(a, 170, 1360, "START", "lab mid sm");
          var b = el("g", {}, svg);
          K.server(b, 470, 1130, 130);
          K.txt(b, 470, 1360, "1. UP", "lab-fg mid");
          var a1 = K.arrow(svg, [240, 1220], [370, 1220]);
          K.drawArrow(tl, a1, C.up - 0.3, 0.3);
          K.pop(tl, b, C.up - 0.1);
          var c = el("g", {}, svg);
          VH.three(c, 830, 1200, 56, 100);
          K.txt(c, 830, 1360, "2. OUT", "lab-fg mid");
          var a2 = K.arrow(svg, [580, 1220], [700, 1220]);
          K.drawArrow(tl, a2, C.outw - 0.3, 0.3);
          K.pop(tl, c, C.outw - 0.1);
          K.popIn(tl, G.pill(svg, 540, 1460, "WHEN ONE BOX ISN'T ENOUGH", { align: "mid", size: 26, h: 48, outline: true }), C.enough - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
