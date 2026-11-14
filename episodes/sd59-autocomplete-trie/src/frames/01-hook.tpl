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
          // Hook (and the cover): don't scan a million words per keystroke; a trie finds suggestions.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var list = K.sheet(svg, 140, 1040, 300, [{ t: "apple", c: "k-code-d" }, { t: "cake", c: "k-code-d" },
            { t: "car", c: "k-code-d" }, { t: "cat", c: "k-code-d" }, { t: "...", c: "k-code-d" }], { lh: 54, dim: true });
          var x = K.cross(svg, 420, 1050, 22);
          K.txt(svg, 290, 1400, "SCAN EVERYTHING", "lab mid sm");
          var t = el("g", { transform: "translate(332 207) scale(0.82)" }, svg);
          TR.trie(t);
          var q = G.pill(svg, 700, 1460, "A TRIE INSTEAD", { align: "mid", size: 28, h: 50 });
          K.punch(tl, list, C.scan - 0.05, 1.04);
          K.punch(tl, q, C.trie - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
