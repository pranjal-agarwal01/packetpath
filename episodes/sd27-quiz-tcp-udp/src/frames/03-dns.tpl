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
          // Two: a DNS lookup. One tiny question, one tiny answer, no setup. Usually UDP.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), mv = el("g", {}, svg);
          K.seg(lines, [350, 1190], [770, 1190], "ln-dim");
          K.laptop(top, 250, 1180, "YOU");
          var dns = K.server(top, 840, 1170, 96, "DNS");
          var q = K.txt(svg, 560, 1150, "ONE QUESTION →", "lab-fg mid sm");
          K.reveal(tl, q, C.question - 0.15);
          K.travel(tl, K.packet(mv), [350, 1180], [770, 1180], C.question - 0.1, 0.6);
          K.light(tl, dns, C.question + 0.45);
          var a = K.txt(svg, 560, 1240, "← ONE ANSWER", "lab-fg mid sm");
          K.reveal(tl, a, C.answer - 0.15);
          K.travel(tl, K.packet(mv), [770, 1205], [350, 1205], C.answer - 0.1, 0.6);
          K.pop(tl, G.pill(svg, 540, 1335, "NO SETUP NEEDED", { align: "mid", size: 26, h: 46, outline: true }), C.setup - 0.12);
          K.popIn(tl, QT.answer(svg, "USUALLY UDP"), C.udp - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
