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
          // Hook (and the cover): three apps offline, one command, not a hack. Everything is on screen at frame 1.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg);
          var tiles = [["FACEBOOK", 270], ["INSTAGRAM", 540], ["WHATSAPP", 810]].map(function (a) {
            return MO.tile(top, a[1], 1262, a[0]);
          });
          var head = G.pill(svg, 540, 1078, "NOT A HACK · ONE COMMAND", { align: "mid", size: 30, h: 54 });
          var date = el("text", { x: 150, y: 1452, class: "lab-fg" }, svg);
          date.textContent = "OCT 4, 2021";
          G.pill(svg, 930, 1443, "SOURCE: META POSTMORTEM", { align: "end", size: 22, h: 38, outline: true });
          // only gentle punches on the spoken words; nothing fades in (frame 1 is the cover)
          MO.punch(tl, head, Math.max(0.05, C.hack - 0.05), 1.06);
          MO.punch(tl, head, Math.max(0.05, C.command - 0.05), 1.06);
          MO.punch(tl, tiles[0], C.facebook - 0.05, 1.06);
          MO.punch(tl, tiles[1], C.instagram - 0.05, 1.06);
          MO.punch(tl, tiles[2], C.whatsapp - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
