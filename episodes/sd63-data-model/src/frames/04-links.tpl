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
          // Three: draw the links. One user has many photos, so each photo stores its user's ID.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var u = DM.table(svg, 150, 1060, 300, "USERS", ["id", "name"], 52);
          var ps = [1030, 1180, 1330].map(function (y, i) { return DM.table(svg, 640, y, 290, "PHOTO " + (i + 1), ["user_id"], 46); });
          var links = el("g", {}, svg);
          [1084, 1234, 1384].forEach(function (y) { K.arrow(links, [640, y + 18], [452, 1140], "ln-fg"); });
          K.reveal(tl, links, C.links - 0.1, 0.4);
          K.pop(tl, G.pill(svg, 300, 1330, "ONE → MANY", { align: "mid", size: 28, h: 50 }), C.many - 0.15);
          K.pop(tl, K.txt(svg, 300, 1420, "PHOTO STORES USER_ID", "lab-fg mid sm"), C.stores - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
