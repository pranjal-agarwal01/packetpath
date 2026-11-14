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
          // But a retry can double-send. So each notification gets an ID, and the worker skips any ID it already sent.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var a = NT.note(svg, 330, 1080, "ID 7F3", 300);
          var b = NT.note(svg, 330, 1200, "ID 7F3", 300);
          K.pop(tl, b, C.double - 0.15);
          var ids = K.sheet(svg, 600, 1020, 340, [{ t: "SENT IDS", c: "lab-fg" }, { t: "7F3", c: "k-code" }, { t: "2A9", c: "k-code-d" }], { lh: 50 });
          K.pop(tl, ids, C.worker - 0.15);
          K.popIn(tl, K.cross(svg, 505, 1200, 20), C.skips - 0.1);
          K.fade(tl, b, C.skips, 1, 0.3, 0.4);
          K.pop(tl, G.pill(svg, 540, 1360, "SEEN THIS ID? SKIP IT", { align: "mid", size: 28, h: 50 }), C.already - 0.12);
          K.txt(svg, 540, 1460, "SIMPLIFIED", "lab mid sm");

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
