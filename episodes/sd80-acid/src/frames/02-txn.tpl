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
          // A transaction groups both steps: take from you, add to your friend.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var box = K.card(svg, 540, 1210, 820, 320, null, { dash: true });
          K.txt(box, 170, 1030, "ONE TRANSACTION", "lab-fg");
          K.pop(tl, box, C.transaction - 0.2);
          K.pop(tl, AC.step(svg, 1170, "1", "YOU     - 500"), C.take - 0.15);
          K.pop(tl, AC.step(svg, 1270, "2", "FRIEND  + 500"), C.add - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
