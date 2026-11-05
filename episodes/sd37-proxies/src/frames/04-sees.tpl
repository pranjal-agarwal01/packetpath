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
          // The website only talks to the proxy, which can also block sites and cache pages.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg);
          K.seg(lines, [270, 1190], [410, 1190], "ln");
          K.seg(lines, [630, 1190], [790, 1190], "ln-fg");
          K.laptop(svg, 180, 1180, "YOU", 0.8);
          PX.proxy(svg, 520, 1190, "PROXY");
          K.browser(svg, 880, 1190, 170, 130, "WEBSITE");
          var direct = el("g", {}, svg);
          K.seg(direct, [200, 1090], [870, 1090], "dash");
          K.cross(direct, 535, 1090, 18);
          K.pop(tl, direct, C.only - 0.15);
          K.pop(tl, K.txt(svg, 880, 1336, "SEES: PROXY", "lab-fg mid sm"), C.proxy - 0.15);
          var bl = el("g", {}, svg);
          PX.chip(bl, 340, 1430, "BLOCK SITES");
          K.cross(bl, 490, 1430, 16);
          K.pop(tl, bl, C.block - 0.15);
          K.pop(tl, PX.chip(svg, 720, 1430, "CACHE PAGES"), C.cache - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
