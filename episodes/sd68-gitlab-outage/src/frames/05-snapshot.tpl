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
          // What saved them: a disk snapshot made six hours earlier, for a staging copy.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var ax = el("g", {}, svg);
          K.seg(ax, [160, 1200], [920, 1200], "ln-dim");
          K.pop(tl, ax, C.saved - 0.2);
          var out = el("g", {}, svg);
          K.cross(out, 840, 1200, 22);
          K.txt(out, 840, 1270, "OUTAGE", "lab-fg mid sm");
          K.pop(tl, out, C.saved - 0.1);
          var snap = el("g", {}, svg);
          el("rect", { x: 236, y: 1166, width: 68, height: 68, rx: 10, class: "card-fg" }, snap);
          el("circle", { cx: 270, cy: 1200, r: 16, class: "ln-fg" }, snap);
          K.txt(snap, 270, 1270, "DISK SNAPSHOT", "lab-fg mid sm");
          K.pop(tl, snap, C.snapshot - 0.15);
          var br = el("g", {}, svg);
          el("path", { d: "M270 1110V1095H840V1110", class: "ln-fg" }, br);
          K.txt(br, 555, 1075, "6 HOURS EARLIER", "lab-fg mid");
          K.pop(tl, br, C.six - 0.12);
          K.pop(tl, G.pill(svg, 540, 1400, "TAKEN FOR A STAGING COPY", { align: "mid", size: 26, h: 48, outline: true }), C.staging - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
