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
          // Ten bits name the machine, and twelve count up within the same millisecond.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.txt(svg, 540, 1060, "SNOWFLAKE ID · 64 BITS", "lab-fg mid");
          SF.bar(svg, 1230);
          SF.span(svg, 1230, 1, 42, "sf-mid");
          K.txt(svg, SF.mid(1, 42), 1320, "TIME · 41", "lab mid");
          var m = SF.span(svg, 1230, 42, 52), mb = SF.brace(svg, 1266, 42, 52, "MACHINE · 10");
          var s = SF.span(svg, 1230, 52, 64), sb = SF.brace(svg, 1194, 52, 64, "COUNTER · 12", true);
          K.reveal(tl, m, C.ten - 0.1);
          K.pop(tl, mb, C.machine - 0.15);
          K.reveal(tl, s, C.twelve - 0.1);
          K.pop(tl, sb, C.twelve);
          K.pop(tl, G.pill(svg, 540, 1440, "RESETS EVERY MILLISECOND", { align: "mid", size: 26, h: 46, outline: true }), C.millisecond - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
