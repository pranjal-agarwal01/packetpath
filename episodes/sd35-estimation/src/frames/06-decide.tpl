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
          // Last, decide: one database takes those writes, but that much data means planning to shard.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var one = el("g", {}, svg);
          K.db(one, 300, 1110, 90, 110, null, true);
          K.txt(one, 300, 1310, "400 WRITES/s", "lab-fg mid");
          K.check(one, 400, 1095, 20);
          K.pop(tl, one, C.database - 0.15);
          var sh = el("g", {}, svg);
          [670, 790, 910].forEach(function (x) { K.db(sh, x, 1130, 48, 80, null, false); });
          K.txt(sh, 790, 1310, "36 TB → SHARDS", "lab-fg mid");
          K.pop(tl, sh, C.data - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1440, "PLAN TO SHARD", { align: "mid", size: 30, h: 54 }), C.shard - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
