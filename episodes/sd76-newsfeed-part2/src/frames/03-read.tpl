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
          // Reading a feed is then fast: just fetch that ready-made list.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var ph = K.phone(svg, 260, 1190, "YOU", 1.1);
          K.pop(tl, ph, C.reading - 0.25);
          var f = NF.feed(svg, 760, 1190, "YOUR FEED", ["981", "975", "960"], { lit: true, w: 260 });
          K.pop(tl, f, C.ready - 0.3);
          var ar = K.arrow(svg, [620, 1190], [330, 1190]);
          K.drawArrow(tl, ar, C.fetch - 0.1, 0.3);
          K.popIn(tl, G.pill(svg, 540, 1430, "ONE FETCH", { align: "mid", size: 30, h: 54 }), C.fast - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
