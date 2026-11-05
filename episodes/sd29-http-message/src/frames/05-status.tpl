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
          // The response starts with a status code. Two hundred means OK. Four oh four, not found.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.txt(svg, 540, 1060, "RESPONSE", "lab-fg mid");
          var ok = el("g", {}, svg);
          K.card(ok, 540, 1150, 620, 96, null, { lit: true });
          K.txt(ok, 540, 1164, "200 OK", "k-code mid", 40);
          var nf = el("g", {}, svg);
          K.card(nf, 540, 1290, 620, 96, null, {});
          K.txt(nf, 540, 1304, "404 Not Found", "k-code-d mid", 40);
          var s = G.pill(svg, 540, 1420, "STATUS CODE FIRST", { align: "mid", size: 26, h: 46, outline: true });
          K.pop(tl, s, C.status - 0.15);
          K.pop(tl, ok, C.two - 0.12);
          K.pop(tl, nf, C.four - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
