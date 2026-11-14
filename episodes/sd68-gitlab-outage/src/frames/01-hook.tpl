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
          // Hook (and the cover): one wrong command deleted GitLab's database; your backups might not work either.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var d = el("g", {}, svg);
          K.db(d, 540, 1040, 130, 140, "PRODUCTION DATABASE", true);
          var x = K.cross(svg, 650, 1030, 26);
          var p = G.pill(svg, 540, 1360, "ONE WRONG COMMAND", { align: "mid", size: 30, h: 54 });
          K.txt(svg, 150, 1462, "JAN 31, 2017", "lab-fg");
          G.pill(svg, 930, 1453, "SOURCE: GITLAB POSTMORTEM", { align: "end", size: 22, h: 38, outline: true });
          K.punch(tl, p, C.wrong - 0.05, 1.06);
          K.punch(tl, x, C.deleted - 0.05, 1.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
