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
          // Replication: the same data copied onto several machines.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg);
          var L = el("g", {}, top), R = el("g", {}, top);
          DB.cyl(L, 260, 1150, 140, 150, { label: "COPY", rows: 3, dimLabel: true });
          DB.cyl(R, 820, 1150, 140, 150, { label: "COPY", rows: 3, dimLabel: true });
          var P = DB.cyl(top, 540, 1150, 140, 150, { label: "PRIMARY", rows: 3 });
          tl.fromTo(L, { opacity: 0, x: 280 }, { opacity: 1, x: 0, duration: 0.55, ease: "power3.out" }, C.copy - 0.1);
          tl.fromTo(R, { opacity: 0, x: -280 }, { opacity: 1, x: 0, duration: 0.55, ease: "power3.out" }, C.copy - 0.1);
          var same = G.pill(svg, 540, 1462, "SAME DATA · 3 MACHINES", { align: "mid", size: 28 });
          DB.pop(tl, same, C.machines - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
