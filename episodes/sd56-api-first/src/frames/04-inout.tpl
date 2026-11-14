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
          // For each call, say what goes in and what comes out. The feed takes a user and a cursor, and returns a page of posts.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var c = K.card(svg, 540, 1060, 400, 80, null, { lit: true });
          K.txt(c, 540, 1071, "GET /feed", "k-code mid");
          var i = K.sheet(svg, 120, 1160, 400, [{ t: "IN", c: "lab-fg" }, { t: "user_id", c: "k-code" }, { t: "cursor", c: "k-code" }], { lh: 50 });
          var o = K.sheet(svg, 560, 1160, 400, [{ t: "OUT", c: "lab-fg" }, { t: "posts[ ]", c: "k-code" }, { t: "next_cursor", c: "k-code" }], { lh: 50 });
          K.pop(tl, i, C.goes - 0.15);
          K.pop(tl, o, C.comes - 0.15);
          K.punch(tl, i.rows[2], C.cursor - 0.05, 1.06);
          K.punch(tl, o.rows[1], C.page - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
