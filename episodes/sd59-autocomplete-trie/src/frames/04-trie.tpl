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
          // A trie stores words letter by letter. Each node is one letter, and words share their prefixes.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var T = TR.trie(svg);
          ["c", "a", "t", "rr", "k", "e", "n", "d", "o", "g"].forEach(function (id, i) {
            K.reveal(tl, T.node[id], C.letter - 0.3 + i * 0.12, 0.25);
            if (T.edge[id]) K.reveal(tl, T.edge[id], C.letter - 0.3 + i * 0.12, 0.25);
          });
          K.pop(tl, K.txt(svg, 840, 1250, "ONE LETTER", "lab-fg mid sm"), C.node - 0.1);
          K.fade(tl, T.hi.c, C.share - 0.1, 0, 1, 0.3);
          K.fade(tl, T.hi.a, C.share, 0, 1, 0.3);
          K.pop(tl, G.pill(svg, 820, 1440, "SHARED PREFIX: CA", { align: "mid", size: 24, h: 44, outline: true }), C.prefixes - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
