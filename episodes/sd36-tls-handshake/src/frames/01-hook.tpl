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
          // Hook (and the cover): your HTTPS key never crosses the internet; both sides make it.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          TL.ends(svg);
          var lk = K.key(svg, 200, 1030, 1.1), rk = K.key(svg, 880, 1030, 1.1);
          K.seg(svg, [310, 1150], [770, 1150], "dash");
          var mid = el("g", {}, svg);
          K.key(mid, 540, 1250, 1, true);
          K.cross(mid, 600, 1225, 18);
          K.txt(mid, 540, 1320, "NEVER SENT", "lab-fg mid");
          var pill = G.pill(svg, 540, 1450, "MADE ON BOTH ENDS", { align: "mid", size: 30, h: 54 });
          K.punch(tl, mid, C.never - 0.05, 1.08);
          K.punch(tl, lk, C.both - 0.05, 1.12);
          K.punch(tl, rk, C.sides - 0.05, 1.12);
          K.punch(tl, pill, C.sides + 0.1, 1.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
