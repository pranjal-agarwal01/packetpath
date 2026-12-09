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
          // First, both apps swap connection details through the call's signaling server.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var p = VC.pair(svg, 1320);
          var s = K.server(svg, 540, 1035, 80, "SIGNALING SERVER");
          K.pop(tl, s, C.signaling - 0.25);
          var ar = el("g", {}, svg);
          K.arrow(ar, [280, 1260], [440, 1175]);
          K.arrow(ar, [640, 1175], [800, 1260]);
          K.reveal(tl, ar, C.swap - 0.1, 0.35);
          K.popIn(tl, G.pill(svg, 540, 1300, "MY DETAILS", { align: "mid", size: 24, h: 42, outline: true }), C.details - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
