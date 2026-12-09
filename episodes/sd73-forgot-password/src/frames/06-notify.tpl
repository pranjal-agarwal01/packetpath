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
          // After the reset, it emails you that your password changed.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var done = el("g", {}, svg);
          K.lock(done, 220, 1110, 1.3);
          K.txt(done, 220, 1210, "NEW PASSWORD", "lab-fg mid sm");
          K.pop(tl, done, C.reset - 0.15);
          var ar = K.arrow(svg, [340, 1100], [480, 1100], "ln");
          K.drawArrow(tl, ar, C.emails - 0.2, 0.3);
          var mail = el("g", {}, svg);
          K.envelope(mail, 600, 1100, 150, true);
          el("rect", { x: 700, y: 1050, width: 280, height: 100, rx: 14, class: "card-fg" }, mail);
          K.txt(mail, 840, 1092, "PASSWORD", "lab-fg mid sm");
          K.txt(mail, 840, 1128, "CHANGED", "lab-fg mid sm");
          K.pop(tl, mail, C.emails - 0.05);
          K.popIn(tl, G.pill(svg, 540, 1380, "NOT YOU? NOW YOU KNOW", { align: "mid", size: 28, h: 52, outline: true }), C.changed - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
