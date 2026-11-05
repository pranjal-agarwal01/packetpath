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
          // Two hundred: OK. The request worked, and here's what you asked for.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          SC.big(svg, "200");
          K.popIn(tl, SC.answer(svg, "OK"), C.ok - 0.12);
          var res = el("g", {}, svg);
          K.page(res, 470, 1370, { w: 90, h: 112, lit: true });
          K.check(res, 530, 1325, 18);
          K.txt(res, 590, 1382, "HERE YOU GO", "lab-fg");
          K.pop(tl, res, C.worked - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
