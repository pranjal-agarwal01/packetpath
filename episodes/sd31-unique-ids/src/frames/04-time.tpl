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
          // Twitter's Snowflake fits an ID in 64 bits; 41 of them hold the time, in milliseconds.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.txt(svg, 540, 1060, "SNOWFLAKE ID · 64 BITS", "lab-fg mid");
          var b = SF.bar(svg, 1180);
          K.txt(svg, SF.X0, 1138, "SIGN, UNUSED", "lab sm");
          var t = SF.span(svg, 1180, 1, 42);
          var br = SF.brace(svg, 1216, 1, 42, "TIME · 41 BITS");
          var ms = K.txt(svg, SF.mid(1, 42), 1330, "MILLISECONDS SINCE A FIXED START", "lab mid sm");
          K.punch(tl, b, C.sixtyfour - 0.05, 1.03);
          K.reveal(tl, t, C.fortyone - 0.1);
          K.pop(tl, br, C.time - 0.15);
          K.pop(tl, ms, C.milliseconds - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
