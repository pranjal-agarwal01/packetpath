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
          // Cache hot prefixes, even in the browser. Short prefixes repeat all day.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var br = K.browser(svg, 300, 1150, 300, 200, "BROWSER CACHE");
          var c = el("g", {}, svg);
          ["\"s\"", "\"sy\"", "\"sys\""].forEach(function (p, i) { G.pill(c, 300, 1120 + i * 50, p, { align: "mid", size: 24, h: 38, outline: true }); });
          K.pop(tl, c, C.hot - 0.2);
          K.reveal(tl, br, C.browser - 0.3);
          var srv = K.server(svg, 800, 1150, 90, "EDGE CACHE");
          K.pop(tl, srv, C.cache - 0.25);
          K.popIn(tl, G.pill(svg, 540, 1430, "SHORT PREFIXES REPEAT ALL DAY", { align: "mid", size: 24, h: 44 }), C.repeat - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
