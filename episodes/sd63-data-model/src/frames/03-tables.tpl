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
          // Two: each noun becomes a table, with an ID and only the fields you really need.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var u = DM.table(svg, 160, 1040, 360, "USERS", ["id", "name", "joined_at"], 52);
          var p = DM.table(svg, 560, 1040, 360, "PHOTOS", ["id", "user_id", "url"], 52);
          K.pop(tl, u, C.table - 0.2);
          K.pop(tl, p, C.table);
          var hi = el("g", {}, svg);
          el("rect", { x: 172, y: 1102, width: 336, height: 46, rx: 6, class: "dm-hi" }, hi);
          el("rect", { x: 572, y: 1102, width: 336, height: 46, rx: 6, class: "dm-hi" }, hi);
          K.reveal(tl, hi, C.id - 0.1);
          K.pop(tl, G.pill(svg, 540, 1400, "ONLY THE FIELDS YOU NEED", { align: "mid", size: 26, h: 48, outline: true }), C.need - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
