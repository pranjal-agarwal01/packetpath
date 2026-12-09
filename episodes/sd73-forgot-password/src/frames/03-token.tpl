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
          // It creates a long random token that nobody can guess.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var t = FP.token(svg, 540, 1110);
          K.pop(tl, t, C.creates - 0.1);
          var tags = el("g", {}, svg);
          K.txt(tags, 330, 1220, "LONG", "lab-fg mid");
          K.txt(tags, 750, 1220, "RANDOM", "lab-fg mid");
          K.pop(tl, tags, C.long - 0.1);
          K.popIn(tl, G.pill(svg, 540, 1400, "NOBODY CAN GUESS IT", { align: "mid", size: 30, h: 54 }), C.nobody - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
