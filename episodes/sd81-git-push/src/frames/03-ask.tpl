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
          // Git asks the server which commit each branch points to.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.laptop(svg, 200, 1130, "YOU", 0.8);
          K.server(svg, 880, 1080, 100, "SERVER");
          var q = el("g", {}, svg);
          K.arrow(q, [320, 1110], [790, 1110], "ln-fg");
          K.txt(q, 555, 1085, "WHICH COMMITS?", "lab-fg mid sm");
          K.pop(tl, q, C.asks - 0.15);
          var r = K.sheet(svg, 300, 1300, 480, [{ t: "main → 7c41d0…", c: "k-code" }], { lh: 52 });
          K.pop(tl, r, C.branch - 0.15);
          K.reveal(tl, K.txt(svg, 540, 1440, "EACH BRANCH POINTS TO ONE COMMIT", "lab mid sm"), C.points - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
