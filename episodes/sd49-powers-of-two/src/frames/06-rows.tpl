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
          // A billion rows of a hundred bytes is a hundred gigabytes. That fits on one disk.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var s = K.sheet(svg, 150, 1030, 520, [{ t: "row 1          100 B", c: "k-code-d" }, { t: "row 2          100 B", c: "k-code-d" },
            { t: "...", c: "k-code-d" }, { t: "row 1,000,000,000", c: "k-code" }], { lh: 48 });
          K.pop(tl, s, C.billion - 0.15);
          K.fade(tl, s.rows[0], C.hundred - 0.1, 0.4, 1, 0.25);
          var r = K.txt(svg, 860, 1150, "100 GB", "k-num");
          K.popIn(tl, r, C.gigabytes - 0.1);
          var d = el("g", {}, svg);
          K.card(d, 860, 1330, 220, 130, null, { lit: true });
          el("circle", { cx: 860, cy: 1330, r: 40, class: "ring" }, d);
          el("circle", { cx: 860, cy: 1330, r: 8, class: "fg" }, d);
          K.txt(d, 860, 1450, "ONE DISK", "lab-fg mid");
          K.pop(tl, d, C.disk - 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
