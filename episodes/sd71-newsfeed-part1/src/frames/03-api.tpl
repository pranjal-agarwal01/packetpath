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
          // The app then calls create post, with your caption and the photo's link.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var ph = NF.phonePhoto(svg, 180, 1080, "APP");
          var s = K.server(svg, 880, 1040, 100, "POST SERVICE");
          var ar = K.arrow(svg, [270, 1060], [790, 1060]);
          K.drawArrow(tl, ar, C.calls - 0.1, 0.4);
          var sh = K.sheet(svg, 300, 1180, 520, [{ t: "create post" }, { t: "caption: sunset", c: "k-code-d" },
            { t: "photo: storage link", c: "k-code-d" }]);
          K.pop(tl, sh, C.create - 0.15);
          K.fade(tl, sh.rows[1], C.caption - 0.1, 0.35, 1);
          K.fade(tl, sh.rows[2], C.link - 0.15, 0.35, 1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
