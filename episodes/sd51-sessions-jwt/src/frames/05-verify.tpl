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
          // The server just checks the signature. No lookup, so any server with the key can verify it.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var sv = [250, 540, 830].map(function (x) { return K.server(svg, x, 1080, 70, null); });
          var ok = [250, 540, 830].map(function (x) { return K.check(svg, x, 1220, 22); });
          K.popIn(tl, ok[1], C.checks - 0.1);
          var no = el("g", {}, svg);
          K.db(no, 330, 1330, 50, 50, null, false);
          K.cross(no, 390, 1320, 20);
          K.txt(no, 440, 1370, "NO LOOKUP", "lab-fg");
          K.pop(tl, no, C.lookup - 0.15);
          K.popIn(tl, ok[0], C.any - 0.05);
          K.popIn(tl, ok[2], C.any + 0.1);
          K.pop(tl, G.pill(svg, 540, 1460, "ANY SERVER WITH THE KEY", { align: "mid", size: 26, h: 46, outline: true }), C.key - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
