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
          // Hook (and the cover): you send a friend 500 rupees, the app crashes halfway, your money is still safe.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          AC.acct(svg, 260, 1110, "YOU", "1,000");
          AC.acct(svg, 820, 1110, "FRIEND", "200");
          K.arrow(svg, [440, 1110], [640, 1110], "ln-fg");
          K.txt(svg, 540, 1080, "500", "lab-fg mid sm");
          var x = K.cross(svg, 540, 1170, 26);
          K.txt(svg, 540, 1240, "CRASH, HALFWAY", "lab mid sm");
          var p = G.pill(svg, 540, 1380, "YOUR MONEY IS STILL SAFE", { align: "mid", size: 30, h: 56 });
          K.txt(svg, 540, 1470, "EXAMPLE: 500 RUPEES", "lab mid sm");
          K.punch(tl, x, C.crashes - 0.05, 1.2);
          K.punch(tl, p, C.safe - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
