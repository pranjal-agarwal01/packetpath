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
          // A packet with no entry gets dropped, so by default, strangers can't start a connection to you.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var c = K.cloud(svg, 880, 1080, "STRANGER", 0.6);
          var r = NT.router(svg, 450, 1090, "ROUTER");
          var pk = K.packet(svg, 24);
          K.travel(tl, pk, [780, 1100], [560, 1100], C.packet - 0.2, 0.6);
          var x = K.cross(svg, 590, 1020, 24);
          K.popIn(tl, x, C.dropped - 0.12);
          var t = K.sheet(svg, 220, 1240, 640, [{ t: "PORT 51500 → ?", c: "k-code" }, { t: "NO ENTRY: DROPPED", c: "lab-fg" }], { lh: 54 });
          K.pop(tl, t, C.entry - 0.2);
          K.pop(tl, G.pill(svg, 540, 1450, "BY DEFAULT, NO WAY IN", { align: "mid", size: 26, h: 46, outline: true }), C.default - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
