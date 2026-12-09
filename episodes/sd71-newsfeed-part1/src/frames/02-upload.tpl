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
          // The photo uploads straight to object storage, not the database.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var ph = NF.phonePhoto(svg, 200, 1130, "PHONE");
          var cl = K.cloud(svg, 800, 1020, "OBJECT STORAGE", 1.1);
          var ar = K.arrow(svg, [290, 1080], [660, 1040]);
          K.drawArrow(tl, ar, C.uploads - 0.1, 0.4);
          K.pop(tl, cl, C.object - 0.15);
          var d = el("g", {}, svg);
          K.db(d, 800, 1250, 70, 70, "DATABASE");
          K.cross(d, 880, 1250, 20);
          K.pop(tl, d, C.database - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
