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
          // Your commits, folders and files are objects, each named by a hash of its content.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          [[C.commits, "COMMIT", "9f2c1e…"], [C.folders, "TREE (FOLDER)", "4b8a07…"], [C.files, "BLOB (FILE)", "d1c5aa…"]].forEach(function (r, k) {
            var g = el("g", {}, svg), y = 1080 + k * 110;
            el("rect", { x: 160, y: y - 44, width: 760, height: 88, rx: 14, class: "card-fg" }, g);
            K.txt(g, 200, y + 10, r[1], "lab-fg");
            K.txt(g, 880, y + 10, r[2], "k-code-d end");
            K.pop(tl, g, r[0] - 0.15);
          });
          K.pop(tl, G.pill(svg, 540, 1440, "NAME = HASH OF ITS CONTENT", { align: "mid", size: 28, h: 52 }), C.hash - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
