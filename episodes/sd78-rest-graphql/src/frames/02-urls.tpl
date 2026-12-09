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
          // REST gives each resource its own URL: users, posts, comments.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.reveal(tl, K.txt(svg, 540, 1060, "ONE URL PER RESOURCE", "lab-fg mid"), C.resource - 0.2);
          [[C.users, "GET /users/7"], [C.posts, "GET /users/7/posts"], [C.comments, "GET /posts/42/comments"]].forEach(function (r, k) {
            var g = el("g", {}, svg), y = 1170 + k * 110;
            el("rect", { x: 170, y: y - 40, width: 740, height: 80, rx: 12, class: "card-fg" }, g);
            K.txt(g, 200, y + 11, r[1], "k-code");
            K.pop(tl, g, r[0] - 0.15);
          });

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
