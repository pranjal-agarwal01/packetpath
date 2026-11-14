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
          // Keep the trie in memory, split across servers by prefix, with copies to share the load.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.txt(svg, 540, 1040, "IN MEMORY, SPLIT BY PREFIX", "lab-fg mid");
          var ss = [["A–H", 260], ["I–P", 540], ["Q–Z", 820]].map(function (r, i) {
            var g = el("g", {}, svg);
            K.server(g, r[1], 1130, 80, r[0]);
            K.pop(tl, g, C.split - 0.2 + i * 0.15);
            return g;
          });
          var cp = el("g", {}, svg);
          [260, 540, 820].forEach(function (x) { K.server(cp, x + 40, 1330, 50, null); });
          K.txt(cp, 540, 1450, "+ COPIES FOR LOAD", "lab-fg mid sm");
          K.pop(tl, cp, C.copies - 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
