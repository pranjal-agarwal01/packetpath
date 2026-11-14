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
          // To complete CA, walk down C, then A. Every word below that node starts with CA.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var T = TR.trie(svg);
          K.fade(tl, T.hi.c, C.c - 0.05, 0, 1, 0.25);
          K.fade(tl, T.hi.a, C.a - 0.05, 0, 1, 0.25);
          var sub = el("rect", { x: 180, y: 1290, width: 410, height: 170, rx: 16, class: "tr-sub" }, svg);
          K.reveal(tl, sub, C.below - 0.1);
          K.fade(tl, T.node.d, C.below, 1, 0.3, 0.3);
          K.fade(tl, T.node.o, C.below, 1, 0.3, 0.3);
          K.fade(tl, T.node.g, C.below, 1, 0.3, 0.3);
          K.pop(tl, K.txt(svg, 800, 1440, "ALL START WITH CA", "lab-fg mid"), C.starts - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
