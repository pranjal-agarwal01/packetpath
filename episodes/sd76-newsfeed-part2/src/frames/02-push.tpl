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
          // Fan-out on write: your new post's ID is copied into every follower's feed.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var pc = NF.post(svg, 250, 1200, "POST 981", true);
          K.pop(tl, pc, C.post - 0.25);
          var feeds = [1060, 1210, 1360].map(function (y) { return NF.feed(svg, 790, y, "FEED", ["981"], { w: 200 }); });
          feeds.forEach(function (f, i) { K.pop(tl, f, C.follower - 0.3 + i * 0.12); });
          var ar = el("g", {}, svg);
          [1060, 1210, 1360].forEach(function (y) { K.arrow(ar, [350, 1200], [680, y]); });
          K.reveal(tl, ar, C.copied - 0.1, 0.35);
          K.txt(svg, 930, 1478, "SIMPLIFIED", "lab end sm");
          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
