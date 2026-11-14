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
          // Four: your domain uses a single DNS provider. If it fails, lookups for your site fail.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg);
          K.seg(lines, [300, 1200], [390, 1200], "ln");
          K.seg(lines, [690, 1200], [790, 1200], "dash");
          K.browser(svg, 210, 1200, 160, 120, null);
          var dns = SP.box(svg, 540, 1200, 300, "DNS PROVIDER");
          K.server(svg, 870, 1170, 70, "YOUR SITE");
          K.pop(tl, K.txt(svg, 540, 1290, "ONLY ONE", "lab mid sm"), C.single - 0.1);
          SP.answer(tl, svg, 685, 1152, 0, C.fails);
          K.pop(tl, G.pill(svg, 540, 1440, "LOOKUPS FAIL", { align: "mid", size: 30, h: 54 }), C.lookups - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
