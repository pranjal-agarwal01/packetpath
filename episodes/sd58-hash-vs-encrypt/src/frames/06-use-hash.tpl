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
          // Use hashing when you only need to check, like passwords, with a slow hash such as bcrypt and a salt.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var f = HE.print(svg, 540, 1060, null);
          K.txt(svg, 540, 1175, "HASH WHEN YOU ONLY CHECK", "lab-fg mid");
          var row = el("g", {}, svg);
          K.txt(row, 170, 1270, "login hash", "k-code-d");
          K.txt(row, 540, 1270, "=", "k-code mid");
          K.txt(row, 910, 1270, "stored hash", "k-code-d end");
          K.check(row, 540, 1330, 18);
          K.pop(tl, row, C.passwords - 0.2);
          var s = el("g", {}, svg);
          G.pill(s, 380, 1430, "SLOW: BCRYPT", { align: "mid", size: 24, h: 44 });
          G.pill(s, 720, 1430, "+ A SALT", { align: "mid", size: 24, h: 44, outline: true });
          K.pop(tl, s, C.slow - 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
