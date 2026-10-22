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
          // Hook (and the cover): requests pour into one database that can't keep up. Two fixes.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          DB.seg(lines, [170, 1262], [730, 1262], "ln");
          el("text", { x: 170, y: 1330, class: "lab" }, top).textContent = "REQUESTS";
          var db = DB.cyl(top, 820, 1170, 160, 170, { label: "DATABASE", rows: 3 });
          var full = G.pill(svg, 820, 1090, "CAN'T KEEP UP", { align: "mid", size: 28 });
          // a dense stream already flowing at frame 1 (frame 1 is the cover)
          var K = 10, X0 = 180, X1 = 730, ps = [];
          for (var i = 0; i < K; i++) { var p = DB.packet(req); p.setAttribute("opacity", 1); ps.push(p); }
          var S = { p: 0 };
          function draw() {
            for (var i = 0; i < K; i++) {
              var f = ((i / K) + S.p) % 1, x = X0 + f * (X1 - X0);
              ps[i].setAttribute("transform", "translate(" + x.toFixed(1) + " 1252)");
            }
          }
          draw();
          tl.fromTo(S, { p: 0 }, { p: C.dur * 0.9, duration: C.dur, ease: "none", onUpdate: draw }, 0);
          DB.pulse(tl, full, C.cant, 1.12);
          var fixes = G.pill(svg, 540, 1462, "2 FIXES: COPY · SPLIT", { align: "mid", size: 28, outline: true });
          DB.pop(tl, fixes, C.fixes - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
