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
          // Five: sharding splits your data across machines. Replication copies it, so one dead machine doesn't take it offline.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var s1 = K.db(svg, 300, 1060, 90, 100, "SHARD A-M", true);
          var s2 = K.db(svg, 780, 1060, 90, 100, "SHARD N-Z", true);
          K.pop(tl, s1, C.splits - 0.15);
          K.pop(tl, s2, C.machines - 0.2);
          var reps = el("g", {}, svg);
          K.db(reps, 300, 1300, 70, 70, "COPY");
          K.db(reps, 780, 1300, 70, 70, "COPY");
          K.pop(tl, reps, C.copies - 0.2);
          var x = K.cross(svg, 300, 1110, 26);
          K.popIn(tl, x, C.dead - 0.1);
          K.pop(tl, G.pill(svg, 540, 1500, "STILL ONLINE", { align: "mid", size: 28, h: 50 }), C.offline - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
