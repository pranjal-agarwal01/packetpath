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
          // So each machine can make 4,096 IDs per millisecond, roughly in time order.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var big = K.txt(svg, 540, 1170, "4,096", "k-big");
          var sub = K.txt(svg, 540, 1240, "IDs PER MILLISECOND, PER MACHINE", "lab-fg mid");
          var why = K.txt(svg, 540, 1310, "12 BITS = 4,096 VALUES", "k-code-d mid", 28);
          K.popIn(tl, big, C.four - 0.1);
          K.pop(tl, sub, C.millisecond - 0.2);
          K.pop(tl, why, C.millisecond + 0.2);
          K.pop(tl, G.pill(svg, 540, 1440, "ROUGHLY IN TIME ORDER", { align: "mid", size: 30, h: 54 }), C.order - 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
