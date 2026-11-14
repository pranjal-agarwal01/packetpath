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
          // One: a bank transfer. Money leaves one account and lands in another, together or not at all. SQL.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var a = K.card(svg, 270, 1110, 300, 130, null, { lit: true });
          K.txt(a, 270, 1095, "ACCOUNT A", "lab-fg mid");
          var b = K.card(svg, 810, 1110, 300, 130, null, { lit: true });
          K.txt(b, 810, 1095, "ACCOUNT B", "lab-fg mid");
          var minus = K.txt(svg, 270, 1145, "− 100", "lab mid");
          var plus = K.txt(svg, 810, 1145, "+ 100", "lab mid");
          var ar = K.arrow(svg, [440, 1110], [640, 1110]);
          K.reveal(tl, minus, C.leaves - 0.1);
          K.drawArrow(tl, ar, C.leaves, 0.4);
          K.reveal(tl, plus, C.lands - 0.1);
          K.pop(tl, G.pill(svg, 540, 1300, "TOGETHER OR NOT AT ALL", { align: "mid", size: 28, h: 50, outline: true }), C.together - 0.12);
          K.popIn(tl, QS.answer(svg, "SQL"), C.sql - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
