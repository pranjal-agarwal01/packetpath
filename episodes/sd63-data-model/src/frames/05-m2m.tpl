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
          // Many-to-many, like users following users, gets its own table: follower and followee.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var a = DM.table(svg, 130, 1080, 230, "USERS", ["id"]);
          var b = DM.table(svg, 720, 1080, 230, "USERS", ["id"]);
          var f = DM.table(svg, 390, 1220, 300, "FOLLOWS", ["follower_id", "followee_id"], 52);
          K.pop(tl, f, C.own - 0.15);
          var l1 = K.arrow(svg, [390, 1300], [300, 1190]);
          var l2 = K.arrow(svg, [690, 1352], [780, 1190]);
          K.drawArrow(tl, l1, C.follower - 0.1, 0.35);
          K.drawArrow(tl, l2, C.followee - 0.1, 0.35);
          K.pop(tl, K.txt(svg, 540, 1060, "MANY TO MANY", "lab-fg mid"), 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
