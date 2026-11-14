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
          // Authentication asks one thing: who are you? You prove it with a password, a code, or a passkey.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.person(svg, 540, 1110, 1.1);
          var q = G.pill(svg, 540, 1240, "WHO ARE YOU?", { align: "mid", size: 30, h: 54 });
          K.pop(tl, q, C.who - 0.15);
          [[C.password, 270, "PASSWORD"], [C.code, 540, "CODE"], [C.passkey, 810, "PASSKEY"]].forEach(function (r) {
            var g = el("g", {}, svg);
            K.card(g, r[1], 1380, 230, 76, r[2], { lit: true, size: 26 });
            K.pop(tl, g, r[0] - 0.12);
          });

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
