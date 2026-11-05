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
          // Now the slow server gets those requests twice, plus all the new ones.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.server(svg, 280, 1220, 110, "SLOW SERVER");
          K.txt(svg, 750, 1450, "ITS QUEUE", "lab mid");
          var first = RS.block(svg, 1370, "FIRST TRIES", false);
          var again = RS.block(svg, 1290, "RETRIES", true);
          var fresh = RS.block(svg, 1210, "NEW REQUESTS", true);
          K.pop(tl, again, C.twice - 0.15);
          K.pop(tl, fresh, C.new - 0.15);
          K.pop(tl, G.pill(svg, 750, 1110, "MORE WORK, SAME SPEED", { align: "mid", size: 24, h: 44, outline: true }), C.new + 0.35);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
