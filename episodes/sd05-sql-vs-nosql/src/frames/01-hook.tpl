<!doctype html>
<html>
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .big { font: 600 60px "Geist Mono", monospace; fill: #f2f2f0; text-anchor: middle; letter-spacing: 0.02em; }
      </style>
      <div id="root" data-composition-id="__ID__" data-width="1080" data-height="1920">
        <div id="__ID__-pw" class="pw"><svg id="__ID__-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"></svg></div>
      </div>
      <script>
        /*__LIB__*/
        /*__SCENE__*/
        /*__CUES__*/
        (function () {
          // Hook (and the cover): SQL vs NoSQL side by side. Pick by reason, not habit.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var L = el("g", {}, svg), R = el("g", {}, svg);
          el("text", { x: 300, y: 1070, class: "big" }, L).textContent = "SQL";
          SQ.table(L, 190, 1120, [70, 150], ["id", "name"], [["1", "Asha"], ["2", "Ravi"], ["3", "Meera"]]);
          el("text", { x: 780, y: 1070, class: "big" }, R).textContent = "NoSQL";
          SQ.doc(R, 650, 1120, 270, ["name: Asha", "plan: pro", "tags: [..]"]);
          var vs = G.pill(svg, 540, 1235, "VS", { align: "mid", size: 30 });
          var how = G.pill(svg, 540, 1462, "HOW DO YOU PICK?", { align: "mid", size: 32, h: 60 });
          SQ.pulse(tl, L, C.sql, 1.05);
          SQ.pulse(tl, R, C.nosql, 1.05);
          SQ.pulse(tl, how, C.rule);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
