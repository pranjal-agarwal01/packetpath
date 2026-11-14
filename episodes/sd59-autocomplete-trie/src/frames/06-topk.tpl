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
          // Store the top few suggestions at each node, so you never search the whole branch.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var T = TR.trie(svg);
          T.hi.a.setAttribute("opacity", 1);
          var c = K.sheet(svg, 760, 1040, 210, [{ t: "AT NODE A", c: "lab-fg sm" }, { t: "1 car", c: "k-code" }, { t: "2 cat", c: "k-code" }, { t: "3 cake", c: "k-code" }], { lh: 50 });
          K.pop(tl, c, C.top - 0.15);
          K.pop(tl, K.txt(svg, 865, 1340, "TOP, STORED", "lab-fg mid sm"), C.suggestions - 0.1);
          K.pop(tl, G.pill(svg, 760, 1440, "NO BRANCH SEARCH", { align: "mid", size: 26, h: 46 }), C.never - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
