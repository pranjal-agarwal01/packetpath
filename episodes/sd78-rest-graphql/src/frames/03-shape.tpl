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
          // Each returns a fixed shape: often too much, or too little.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var s = K.sheet(svg, 170, 1020, 460, [{ t: "{ id: 7,", c: "k-code" }, { t: "  name: \"Asha\",", c: "k-code" },
            { t: "  bio: …,", c: "k-code-d" }, { t: "  joined: …,", c: "k-code-d" }, { t: "  settings: … }", c: "k-code-d" }], { lh: 48 });
          K.pop(tl, s, C.fixed - 0.25);
          K.popIn(tl, G.pill(svg, 790, 1140, "TOO MUCH", { align: "mid", size: 28, h: 50, outline: true }), C.much - 0.12);
          var miss = el("g", {}, svg);
          K.qmark(miss, 790, 1330, 26);
          K.txt(miss, 790, 1410, "NO POSTS: CALL AGAIN", "lab-fg mid sm");
          K.pop(tl, miss, C.little - 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
