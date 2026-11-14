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
          // Four: ask how you'll read it. A profile loads photos by user and time, so index those two.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.pop(tl, K.phone(svg, 220, 1180, "PROFILE", 0.9), C.profile - 0.15);
          var p = DM.table(svg, 420, 1050, 500, "PHOTOS", ["user_id", "created_at", "url"], 52);
          var hi = el("rect", { x: 432, y: 1112, width: 476, height: 98, rx: 8, class: "dm-hi" }, svg);
          K.reveal(tl, hi, C.user - 0.1);
          K.pop(tl, G.pill(svg, 670, 1350, "INDEX (user_id, created_at)", { align: "mid", size: 24, h: 46 }), C.index - 0.15);
          K.pop(tl, K.txt(svg, 540, 1450, "DESIGN FOR YOUR READS", "lab-fg mid"), C.two - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
