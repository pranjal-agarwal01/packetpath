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
          // Polling: the app asks every few seconds. Most answers are empty.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var e = RT.ends(svg);
          var asks = el("g", {}, svg);
          [1040, 1130, 1220].forEach(function (y) {
            K.arrow(asks, [260, y], [820, y], "ln");
            K.txt(asks, 540, y - 14, "ANYTHING NEW?", "lab mid sm");
          });
          K.pop(tl, asks, C.asks - 0.15);
          var none = el("g", {}, svg);
          K.txt(none, 540, 1300, "NO · NO · NO", "lab-fg mid");
          K.pop(tl, none, C.empty - 0.2);
          K.popIn(tl, G.pill(svg, 540, 1420, "EVERY FEW SECONDS", { align: "mid", size: 28, h: 52, outline: true }), C.seconds - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
