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
          // Hook (and the cover): your app slows down at ten thousand users; buy a bigger server, or more servers.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = G.pill(svg, 540, 1040, "10,000 USERS · SLOWING DOWN", { align: "mid", size: 28, h: 52, outline: true });
          var up = el("g", {}, svg);
          K.server(up, 280, 1200, 140);
          K.txt(up, 280, 1400, "BIGGER", "lab-fg mid");
          var more = el("g", {}, svg);
          VH.three(more, 790, 1250, 64, 135);
          K.txt(more, 790, 1400, "MORE", "lab-fg mid");
          K.txt(svg, 540, 1290, "OR", "lab mid");
          K.punch(tl, top, C.slows - 0.05, 1.05);
          K.punch(tl, up, C.bigger - 0.05, 1.05);
          K.punch(tl, more, C.more - 0.05, 1.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
