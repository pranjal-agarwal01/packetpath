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
          // Hook (and the cover): you tap Sign in with Google, and you're in. Five steps just happened.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var b = K.browser(svg, 540, 1090, 600, 250);
          var btn = K.card(svg, 540, 1110, 470, 84, "SIGN IN WITH GOOGLE", { lit: true, size: 28 });
          var ok = el("g", {}, svg);
          K.check(ok, 420, 1300, 24);
          K.txt(ok, 460, 1311, "YOU'RE IN", "lab-fg");
          var p = G.pill(svg, 540, 1430, "5 STEPS JUST HAPPENED", { align: "mid", size: 30, h: 54 });
          K.punch(tl, btn, C.tap - 0.05, 1.06);
          K.punch(tl, ok, C.in2 - 0.05, 1.1);
          K.punch(tl, p, C.five - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
