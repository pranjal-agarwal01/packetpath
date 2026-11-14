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
          // Five: every login goes through a single auth server. If it's down, nobody can sign in.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg);
          K.seg(lines, [300, 1200], [390, 1200], "ln");
          K.seg(lines, [690, 1200], [790, 1200], "ln");
          var ppl = el("g", {}, svg);
          [1110, 1200, 1290].forEach(function (y) { K.person(ppl, 220, y, 0.35, false); });
          var au = SP.box(svg, 540, 1200, 300, "AUTH SERVER");
          var app = K.server(svg, 870, 1170, 70, "THE APP");
          K.pop(tl, K.txt(svg, 540, 1290, "ONE INSTANCE", "lab mid sm"), C.single - 0.1);
          SP.answer(tl, svg, 685, 1152, 0, C.down);
          K.fade(tl, ppl, C.nobody - 0.1, 1, 0.3, 0.4);
          K.pop(tl, G.pill(svg, 540, 1440, "NOBODY CAN SIGN IN", { align: "mid", size: 30, h: 54 }), C.nobody - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
