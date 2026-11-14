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
          // No valid login at all is a 401, even though it's confusingly named Unauthorized.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var who = el("g", {}, svg);
          K.person(who, 540, 1100, 0.9, true);
          K.qmark(who, 610, 1030, 24);
          K.pop(tl, who, C.valid - 0.2);
          K.reveal(tl, K.txt(svg, 540, 1220, "NO VALID LOGIN", "lab-fg mid"), C.login - 0.1);
          K.popIn(tl, G.pill(svg, 540, 1320, "401 UNAUTHORIZED", { align: "mid", size: 40, h: 70 }), C.four - 0.12);
          K.pop(tl, G.pill(svg, 540, 1440, "REALLY MEANS: NOT AUTHENTICATED", { align: "mid", size: 24, h: 44, outline: true }), C.confusingly - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
