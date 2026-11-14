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
          // Right after requirements, write the API. It's the contract: what clients can ask for, and what they get back.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg);
          K.phone(top, 190, 1150, "CLIENT", 0.95);
          var c = K.card(top, 640, 1150, 300, 130, "API", { lit: true, size: 34 });
          K.server(top, 950, 1120, 86, "SERVER");
          K.pop(tl, c, C.write - 0.15);
          var ask = K.arrow(lines, [260, 1115], [480, 1115]);
          var back = K.arrow(lines, [480, 1185], [260, 1185]);
          K.drawArrow(tl, ask, C.ask - 0.2, 0.35);
          K.reveal(tl, K.txt(svg, 370, 1095, "ASK", "lab mid sm"), C.ask - 0.1);
          K.drawArrow(tl, back, C.back - 0.25, 0.35);
          K.reveal(tl, K.txt(svg, 370, 1225, "GET BACK", "lab mid sm"), C.back - 0.1);
          K.pop(tl, G.pill(svg, 540, 1400, "THE CONTRACT", { align: "mid", size: 32, h: 58 }), C.contract - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
