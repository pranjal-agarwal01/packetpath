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
          // Functional requirements say what the system does: post a photo, follow a friend, see a feed.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          RQ.list(svg, 540, 1215, 640, 380, "FUNCTIONAL · WHAT IT DOES");
          [[C.photo, "POST A PHOTO"], [C.friend, "FOLLOW A FRIEND"], [C.feed, "SEE A FEED"]].forEach(function (r, k) {
            K.pop(tl, RQ.row(svg, 300, 1180 + k * 78, r[1]), r[0] - 0.15);
          });

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
