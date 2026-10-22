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
          // Hook (and the cover): the show isn't coming from the cloud; it streams from a box near your TV.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          NF.seg(lines, [688, 1150], [372, 1286], "dash");
          NF.seg(lines, [600, 1352], [372, 1340], "ln-fg");
          var cl = NF.cloud(top, 790, 1105, "cloud-dim", "CLOUD");
          NF.tv(top, 250, 1330);
          NF.box(top, 662, 1395, 70, "NEAR YOU");
          NF.cross(svg, 530, 1218);
          // the stream from the nearby box is already flowing at frame 1 (frame 1 is the cover)
          NF.stream(tl, req, [600, 1352], [380, 1341], 5, 0, C.dur, 0.45, true);
          var not = G.pill(svg, 330, 1060, "NOT FROM THE CLOUD", { align: "mid", size: 28 });
          NF.punch(tl, not, C.cloud - 0.05, 1.08);
          var simp = G.pill(svg, 870, 1470, "SIMPLIFIED", { align: "mid", size: 22, h: 38, outline: true });

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
