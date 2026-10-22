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
          // Links are opened far more than made, so a cache sits in front of the store.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          US.seg(lines, [170, 1300], [770, 1300], "ln-dim");
          US.txt(top, 150, 1262, "READS", "lab");
          var st = US.cyl(top, 850, 1228, 72, 22, 132, "STORE");
          var ca = el("g", {}, top);
          US.box(ca, 560, 1336, 84);
          US.txt(ca, 560, 1408, "CACHE", "lab-fg", { mid: true });
          var often = G.pill(svg, 540, 1100, "OPENED MORE THAN MADE", { align: "mid", size: 28 });
          // before the cache: every read goes all the way to the store
          [0, 1].forEach(function (k) {
            US.travel(tl, req, [180, 1300], [[[770, 1300], 0.5], [[180, 1300], 0.5]], C.opened - 0.2 + k * 0.45);
          });
          US.pop(tl, often, C.often - 0.1);
          US.pop(tl, ca, C.cache - 0.3);
          // with the cache: reads stop at the cache and come straight back
          [0, 1, 2].forEach(function (k) {
            US.travel(tl, req, [180, 1300], [[[510, 1300], 0.32], [[180, 1300], 0.32]], C.front + 0.05 + k * 0.34);
          });

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
