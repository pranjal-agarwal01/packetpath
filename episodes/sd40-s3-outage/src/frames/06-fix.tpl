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
          // The fix: the tool now removes servers slowly, and never below a system's minimum.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var row = S3.rack(svg, 200, 1200, 10, 76);
          var floor = el("g", {}, svg);
          el("path", { d: "M618 1130V1290", class: "s3-floor" }, floor);
          K.txt(floor, 618, 1110, "MINIMUM", "lab-fg mid");
          [9, 8, 7, 6].forEach(function (k, i) { K.fade(tl, row[k], C.slowly - 0.2 + i * 0.45, 1, 0.15, 0.4); });
          var no = el("g", {}, svg);
          K.cross(no, 300, 1330, 22);
          K.txt(no, 340, 1340, "REFUSED BELOW MINIMUM", "lab-fg");
          K.pop(tl, no, C.minimum - 0.2);
          K.pop(tl, G.pill(svg, 540, 1450, "SLOWLY, AND NEVER TOO FAR", { align: "mid", size: 26, h: 46, outline: true }), C.never - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
