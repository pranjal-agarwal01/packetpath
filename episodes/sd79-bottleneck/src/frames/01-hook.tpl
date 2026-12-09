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
          // Hook (and the cover): your design works for a thousand users; at a million, something breaks first.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var a = el("g", {}, svg);
          K.card(a, 300, 1110, 380, 150, null, { lit: true });
          K.txt(a, 300, 1105, "1,000", "k-num");
          K.txt(a, 300, 1155, "USERS", "lab mid sm");
          K.check(a, 455, 1065, 18);
          var b = el("g", {}, svg);
          K.card(b, 780, 1110, 380, 150, null, { lit: true });
          K.txt(b, 780, 1105, "1,000,000", "k-num");
          K.txt(b, 780, 1155, "USERS", "lab mid sm");
          K.qmark(b, 962, 1040, 20);
          var p = G.pill(svg, 540, 1330, "WHAT BREAKS FIRST?", { align: "mid", size: 32, h: 58 });
          K.txt(svg, 540, 1440, "FIND IT BEFORE IT FINDS YOU", "lab mid sm");
          K.punch(tl, a, C.thousand - 0.05, 1.05);
          K.punch(tl, b, C.million - 0.05, 1.05);
          K.punch(tl, p, C.breaks - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
