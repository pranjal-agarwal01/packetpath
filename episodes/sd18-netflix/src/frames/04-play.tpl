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
          // You press play; the app first asks Netflix's control servers, which do run on Amazon's cloud.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          NF.seg(lines, [372, 1316], [668, 1160], "ln");
          var t = NF.tv(top, 250, 1370, "YOUR TV");
          NF.punch(tl, t.play, C.play - 0.05, 1.3);
          var cl = NF.cloud(top, 760, 1120, "cloud");
          var aws = el("text", { x: 760, y: 1200, class: "lab-fg mid" }, svg);
          aws.textContent = "CONTROL · AWS";
          NF.pop(tl, aws, C.control - 0.1);
          NF.travel(tl, req, [372, 1316], [[[668, 1160], 0.7]], C.asks - 0.15);
          NF.punch(tl, cl, C.cloud - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
