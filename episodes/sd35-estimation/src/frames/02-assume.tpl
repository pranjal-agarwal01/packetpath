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
          // First, say your assumptions out loud: ten million daily users, each posting twice a day.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var pad = K.card(svg, 540, 1230, 760, 380, null, { lit: true });
          K.txt(svg, 540, 1100, "ASSUMPTIONS, SAID OUT LOUD", "lab-fg mid");
          var crowd = el("g", {}, svg);
          [0, 1, 2, 3, 4].forEach(function (k) { K.person(crowd, 230 + k * 62, 1210, 0.5); });
          K.txt(crowd, 560, 1225, "10M USERS A DAY", "mono-fg");
          K.pop(tl, crowd, C.million - 0.2);
          var posts = el("g", {}, svg);
          K.page(posts, 260, 1330, { w: 60, h: 76, lit: true });
          K.page(posts, 340, 1330, { w: 60, h: 76, lit: true });
          K.txt(posts, 560, 1345, "× 2 POSTS EACH", "mono-fg");
          K.pop(tl, posts, C.twice - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
