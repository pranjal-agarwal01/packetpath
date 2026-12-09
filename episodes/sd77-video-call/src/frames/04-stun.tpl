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
          // A STUN server tells it: here's the address the internet sees.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lp = K.laptop(svg, 230, 1180, "YOU", 0.9);
          var s = K.server(svg, 830, 1060, 80, "STUN SERVER");
          K.pop(tl, s, C.stun - 0.25);
          var a1 = K.arrow(svg, [340, 1110], [720, 1110]);
          K.drawArrow(tl, a1, C.stun - 0.05, 0.35);
          var rep = el("g", {}, svg);
          K.arrow(rep, [720, 1230], [340, 1230]);
          G.pill(rep, 540, 1330, "YOU ARE 203.0.113.7", { align: "mid", size: 28, h: 52 });
          K.pop(tl, rep, C.address - 0.25);
          K.reveal(tl, K.txt(svg, 540, 1430, "THE ADDRESS THE INTERNET SEES", "lab-fg mid"), C.sees - 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
