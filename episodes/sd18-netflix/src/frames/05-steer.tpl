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
          // The control servers pick the best nearby box with your show and send back where to stream from.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          NF.seg(lines, [292, 1188], [248, 1312], "ln-dim");
          NF.cloud(top, 300, 1090, "cloud", "CONTROL · AWS");
          NF.tv(top, 230, 1400);
          var far = NF.box(top, 860, 1420, 64, "BOX 1"), near = NF.box(top, 620, 1420, 64, "BOX 2");
          far.setAttribute("opacity", 0.45);
          tl.fromTo(near.hi, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.nearby - 0.1);
          var ring = el("circle", { cx: 620, cy: 1384, r: 64, class: "ring" }, svg);
          tl.fromTo(ring, { opacity: 0, scale: 0.7, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }, C.box - 0.1);
          NF.travel(tl, req, [292, 1188], [[[248, 1312], 0.5]], C.send - 0.1);
          var where = G.pill(svg, 600, 1236, "STREAM FROM: BOX 2", { align: "mid", size: 26 });
          NF.pop(tl, where, C.stream - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
