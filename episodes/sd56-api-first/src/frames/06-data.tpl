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
          // The calls also tell you what data to store, and which reads must be fast. The boxes follow from them.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg);
          var a = AP.api(svg, 120, 1020, 380, ["POST /photos", "GET  /feed"]);
          var d = el("g", {}, svg);
          K.db(d, 800, 1030, 100, 100, "PHOTOS");
          K.pop(tl, d, C.store - 0.15);
          var ca = K.card(svg, 800, 1330, 300, 90, "FEED CACHE", { lit: true, size: 26 });
          K.pop(tl, ca, C.fast - 0.15);
          var l1 = K.arrow(lines, [510, 1110], [680, 1080]);
          var l2 = K.arrow(lines, [510, 1166], [640, 1310]);
          K.drawArrow(tl, l1, C.store - 0.3, 0.35);
          K.drawArrow(tl, l2, C.fast - 0.3, 0.35);
          K.pop(tl, G.pill(svg, 310, 1440, "THE BOXES FOLLOW", { align: "mid", size: 26, h: 48, outline: true }), C.boxes - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
