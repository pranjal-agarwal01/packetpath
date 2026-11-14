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
          // Hook (and the cover): don't call us, we'll call you; a webhook stops polling.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg);
          WH.ends(top);
          var polls = el("g", {}, svg);
          [1040, 1080, 1120].forEach(function (y) { K.arrow(polls, [300, y], [760, y], "ln"); });
          K.txt(polls, 530, 1020, "IS IT DONE?", "lab mid sm");
          K.cross(svg, 530, 1080, 22);
          var hook = K.arrow(lines, [760, 1250], [300, 1250]);
          K.txt(svg, 530, 1230, "WE’LL CALL YOU", "lab-fg mid sm");
          var p = G.pill(svg, 540, 1400, "WEBHOOK", { align: "mid", size: 36, h: 62 });
          K.punch(tl, p, C.webhook - 0.05, 1.06);
          K.punch(tl, polls, C.polling - 0.05, 1.04);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
