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
          // Put a rough number on each: requests per second, or data per day.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var ch = BN.chain(svg, 1110);
          var nums = el("g", {}, svg);
          K.txt(nums, 240, 1220, "5K REQ/S", "lab-fg mid sm");
          K.txt(nums, 540, 1220, "5K REQ/S", "lab-fg mid sm");
          K.txt(nums, 840, 1220, "15K QUERIES/S", "lab-fg mid sm");
          K.pop(tl, nums, C.requests - 0.15);
          var d = G.pill(svg, 840, 1300, "+ 50 GB / DAY", { align: "mid", size: 26, h: 46, outline: true });
          K.pop(tl, d, C.data - 0.15);
          K.reveal(tl, K.txt(svg, 540, 1430, "EXAMPLE NUMBERS, ROUGH IS FINE", "lab mid sm"), C.rough - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
