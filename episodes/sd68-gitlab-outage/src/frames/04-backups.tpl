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
          // The regular database dumps had been failing quietly: wrong tool version, and the alert emails were rejected.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.txt(svg, 540, 1050, "THE BACKUPS", "lab-fg mid");
          [[C.dumps, "DATABASE DUMPS", "WRONG VERSION"], [C.alert, "FAILURE EMAILS", "REJECTED"]].forEach(function (r, k) {
            var g = el("g", {}, svg), y = 1160 + k * 130;
            el("rect", { x: 160, y: y - 48, width: 760, height: 96, rx: 14, class: "card-fg" }, g);
            K.txt(g, 200, y - 6, r[1], "lab-fg");
            K.txt(g, 200, y + 30, r[2], "lab sm");
            K.cross(g, 860, y, 22);
            K.pop(tl, g, r[0] - 0.15);
          });
          K.pop(tl, G.pill(svg, 540, 1440, "FAILING QUIETLY", { align: "mid", size: 28, h: 50, outline: true }), C.quietly - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
