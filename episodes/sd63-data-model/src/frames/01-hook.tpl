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
          // Hook (and the cover): before you draw servers, sketch your data model.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var sv = el("g", { opacity: 0.35 }, svg);
          K.server(sv, 230, 1080, 60, null);
          K.server(sv, 230, 1230, 60, null);
          K.txt(sv, 230, 1380, "SERVERS: LATER", "lab mid sm");
          var u = DM.table(svg, 420, 1030, 230, "USERS", ["id", "name"]);
          var p = DM.table(svg, 700, 1030, 250, "PHOTOS", ["id", "user_id", "url"]);
          var a = K.arrow(svg, [700, 1150], [652, 1100]);
          var q = G.pill(svg, 680, 1400, "DATA MODEL FIRST", { align: "mid", size: 28, h: 50 });
          K.punch(tl, u, C.data - 0.05, 1.05);
          K.punch(tl, p, C.model - 0.05, 1.05);
          K.punch(tl, q, C.four - 0.05, 1.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
