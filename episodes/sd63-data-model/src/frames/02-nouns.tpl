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
          // One: find the nouns. For a photo app, that's users, photos, likes and follows.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.pop(tl, K.phone(svg, 540, 1100, "A PHOTO APP", 0.9), C.photo - 0.2);
          [[C.users, 240, "USERS"], [C.photos, 440, "PHOTOS"], [C.likes, 640, "LIKES"], [C.follows, 850, "FOLLOWS"]].forEach(function (r) {
            K.popIn(tl, G.pill(svg, r[1], 1360, r[2], { align: "mid", size: 26, h: 48 }), r[0] - 0.1);
          });
          K.pop(tl, K.txt(svg, 540, 1450, "THE NOUNS", "lab mid"), C.nouns - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
