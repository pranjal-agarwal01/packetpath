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
          // Take a photo app. List the core calls: post a photo, get a user's feed, like a post.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.txt(svg, 540, 1060, "PHOTO APP · CORE CALLS", "lab-fg mid");
          [[C.post, "POST /photos", "UPLOAD"], [C.feed, "GET  /feed", "READ"], [C.like, "POST /likes", "LIKE"]].forEach(function (r, k) {
            var g = el("g", {}, svg), y = 1160 + k * 100;
            el("rect", { x: 200, y: y - 38, width: 680, height: 76, rx: 12, class: "card-fg" }, g);
            K.txt(g, 230, y + 11, r[1], "k-code");
            K.txt(g, 850, y + 9, r[2], "lab end sm");
            K.pop(tl, g, r[0] - 0.12);
          });

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
