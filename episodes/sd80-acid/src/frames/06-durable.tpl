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
          // Durable: once it says done, a crash can't undo it.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var d = el("g", {}, svg);
          K.db(d, 300, 1080, 110, 130, "SAVED TO DISK", true);
          K.check(d, 400, 1060, 22);
          K.pop(tl, d, C.done - 0.2);
          var c = el("g", {}, svg);
          K.cross(c, 760, 1150, 30);
          K.txt(c, 760, 1230, "CRASH", "lab-fg mid");
          K.pop(tl, c, C.crash - 0.12);
          K.popIn(tl, G.pill(svg, 540, 1430, "STILL THERE AFTER RESTART", { align: "mid", size: 28, h: 52 }), C.undo - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
