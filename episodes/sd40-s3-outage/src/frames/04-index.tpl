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
          // Those servers also ran S3's index, which tracks where every object lives. No index, no reads or writes.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var idx = K.sheet(svg, 190, 1030, 700, [{ t: "S3 INDEX (SIMPLIFIED)", c: "lab-fg" }, { t: "photo.jpg   → rack 12", c: "k-code-d" },
            { t: "report.pdf  → rack 3", c: "k-code-d" }, { t: "backup.zip  → rack 7", c: "k-code-d" }], { lh: 50 });
          K.pop(tl, idx, C.index - 0.15);
          var no = el("g", {}, svg);
          [[380, "NO READS"], [700, "NO WRITES"]].forEach(function (r) {
            G.pill(no, r[0], 1360, r[1], { align: "mid", size: 28, h: 50 });
          });
          K.fade(tl, idx, C.reads - 0.3, 1, 0.3, 0.4);
          K.pop(tl, no, C.reads - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
