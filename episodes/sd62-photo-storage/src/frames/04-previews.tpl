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
          // Add smaller versions for previews. Say a hundred kilobytes per photo: a tenth of a terabyte more.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var big = PS.photo(svg, 280, 1130, 1.4);
          var mid = PS.photo(svg, 470, 1150, 0.9);
          var sm = PS.photo(svg, 600, 1160, 0.6);
          K.pop(tl, mid, C.smaller - 0.2);
          K.pop(tl, sm, C.smaller);
          var each = K.txt(svg, 800, 1150, "+100 KB EACH", "k-code mid");
          var line = K.txt(svg, 780, 1290, "+ 0.1 TB", "k-num mid");
          K.reveal(tl, each, C.hundred - 0.2);
          K.popIn(tl, line, C.tenth - 0.15);
          var t0 = PS.total(svg, "2 TB", true);
          K.fade(tl, t0, C.more - 0.15, 1, 0, 0.12);
          K.reveal(tl, PS.total(svg, "2.1 TB", true), C.more - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
