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
          // Because GET is safe, browsers, caches and crawlers send it freely, even repeating it.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var b = el("g", {}, svg), c = el("g", {}, svg), w = el("g", {}, svg);
          K.browser(b, 250, 1160, 200, 140, "BROWSERS");
          K.db(c, 540, 1110, 64, 90, "CACHES", false);
          K.server(w, 830, 1150, 84, "CRAWLERS");
          K.pop(tl, b, C.browsers - 0.15);
          K.pop(tl, c, C.caches - 0.15);
          K.pop(tl, w, C.crawlers - 0.15);
          K.pop(tl, G.pill(svg, 540, 1440, "GET, GET, GET: REPEATED FREELY", { align: "mid", size: 26, h: 46, outline: true }), C.repeating - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
