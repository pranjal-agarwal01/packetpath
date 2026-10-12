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
          // Hook (and the cover): you, and the origin server an ocean away. How is it instant?
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg);
          CD.seg(lines, [236, 1345], CD.ORIGIN, "dash");
          CD.origin(top);
          var ph = CD.phone(top, 200, 1390, 74, 120, "YOU");
          var far = G.pill(svg, 470, 1168, "AN OCEAN AWAY", { align: "mid", size: 26, outline: true });
          var how = G.pill(svg, 590, 1455, "HOW?", { align: "mid", size: 40, h: 64 });
          CD.pulse(tl, far, C.ocean);
          CD.pulse(tl, ph.play, C.instantly);
          CD.pulse(tl, how, C.how);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
