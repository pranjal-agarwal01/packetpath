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
          // GET asks for something. It's meant to be safe: it reads, and changes nothing.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), mv = el("g", {}, svg);
          K.browser(svg, 230, 1170, 220, 160, "BROWSER");
          K.server(svg, 850, 1160, 96, "SERVER");
          var ask = K.txt(svg, 540, 1140, "GET /photos/7 →", "k-code mid", 28);
          K.reveal(tl, ask, C.asks - 0.2);
          K.travel(tl, K.packet(mv), [350, 1170], [770, 1170], C.asks - 0.1, 0.6);
          K.pop(tl, G.pill(svg, 540, 1350, "SAFE: IT ONLY READS", { align: "mid", size: 26, h: 46, outline: true }), C.safe - 0.15);
          K.pop(tl, G.pill(svg, 540, 1440, "CHANGES NOTHING", { align: "mid", size: 30, h: 54 }), C.nothing - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
