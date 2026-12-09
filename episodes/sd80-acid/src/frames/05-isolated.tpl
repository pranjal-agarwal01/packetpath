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
          // Isolated: other transactions can't see it half done.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var box = K.card(svg, 330, 1180, 380, 260, null, { dash: true });
          K.txt(box, 330, 1150, "HALF DONE", "lab-fg mid");
          K.txt(box, 330, 1210, "YOU - 500", "k-code-d mid").setAttribute("text-anchor", "middle");
          K.pop(tl, box, C.isolated - 0.2);
          var other = el("g", {}, svg);
          K.card(other, 830, 1180, 220, 120, "OTHER", { lit: true, size: 28 });
          K.txt(other, 830, 1290, "TRANSACTIONS", "lab mid sm");
          K.pop(tl, other, C.other - 0.15);
          var look = el("g", {}, svg);
          K.arrow(look, [710, 1180], [540, 1180], "ln");
          K.cross(look, 625, 1180, 20);
          K.pop(tl, look, C.see - 0.15);
          K.reveal(tl, K.txt(svg, 540, 1430, "THEY SEE BEFORE, OR AFTER", "lab-fg mid"), C.done - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
