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
          // Reads spread across the copies; if one machine dies, another takes over.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var XS = [260, 540, 820], TOPY = 1210;
          XS.forEach(function (x) { DB.seg(lines, [540, 1086], [x, TOPY - 22], "ln-dim"); });
          DB.card(top, 540, 1050, 150, 72, "APP");
          XS.forEach(function (x, k) { DB.cyl(top, x, TOPY, 130, 130, { label: k ? "COPY" : "PRIMARY", rows: 3, dimLabel: k > 0 }); });
          var dead = DB.cyl(top, 820, TOPY, 130, 130, { rows: 3, cls: "dead-c" });
          dead.setAttribute("opacity", 0);
          // reads take turns
          [0, 1, 2].forEach(function (k) {
            DB.travel(tl, req, [540, 1090], [[[XS[k], TOPY - 10], 0.45]], C.spread - 0.15 + k * 0.32);
          });
          tl.fromTo(dead, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.dies - 0.05);
          var no = DB.cross(svg, 820, TOPY + 70);
          tl.fromTo(no, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.dies + 0.05);
          // the next read heads for the dead copy, then goes to the middle one
          DB.travel(tl, req, [540, 1090], [[[700, 1150], 0.3], [[540, TOPY - 10], 0.35]], C.another - 0.25);
          var fo = G.pill(svg, 540, 1462, "FAILOVER", { align: "mid", size: 28 });
          DB.pop(tl, fo, C.over - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
