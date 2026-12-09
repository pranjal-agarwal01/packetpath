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
          // The server returns that shape, nothing extra, in one round trip.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var r = K.sheet(svg, 220, 1020, 640, [{ t: "{ user: {", c: "k-code-d" }, { t: "    name: \"Asha\",", c: "k-code" },
            { t: "    posts: [ … ]", c: "k-code" }, { t: "} }", c: "k-code-d" }], { lh: 52 });
          K.pop(tl, r, C.returns - 0.25);
          K.popIn(tl, G.pill(svg, 540, 1330, "NOTHING EXTRA", { align: "mid", size: 28, h: 50, outline: true }), C.nothing - 0.12);
          K.popIn(tl, G.pill(svg, 540, 1430, "ONE ROUND TRIP", { align: "mid", size: 30, h: 54 }), C.round - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
