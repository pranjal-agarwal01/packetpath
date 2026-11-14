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
          // Hook (and the cover): don't guess latency; know these five numbers.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var rows = [["MEMORY", 1060], ["SSD READ", 1130], ["DATA CENTER TRIP", 1200], ["DISK SEEK", 1270], ["ACROSS THE OCEAN", 1340]];
          var card = K.card(svg, 540, 1200, 760, 400, null, { lit: true });
          var qs = el("g", {}, svg);
          rows.forEach(function (r) {
            K.txt(svg, 200, r[1] + 12, r[0], "lab-fg");
            K.txt(qs, 860, r[1] + 12, "? ? ?", "lab end");
          });
          var five = G.pill(svg, 540, 1460, "KNOW THESE 5 NUMBERS", { align: "mid", size: 30, h: 54 });
          K.punch(tl, qs, C.guess - 0.05, 1.04);
          K.punch(tl, five, C.five - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
