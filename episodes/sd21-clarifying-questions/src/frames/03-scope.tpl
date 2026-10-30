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
          // What must it do? Agree on three core features, and what's out of scope.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var ex = el("text", { x: 540, y: 1032, class: "cq-note mid" }, svg);
          ex.textContent = "A PHOTO APP, FOR EXAMPLE";
          CQ.pop(tl, ex, C.what - 0.1);
          var cues = [C.three, C.core, C.features];
          ["UPLOAD", "FOLLOW", "FEED"].forEach(function (name, i) {
            var g = el("g", {}, svg), x = 250 + i * 290;
            CQ.tile(g, x, 1150, 230, 96, name);
            CQ.check(g, x + 104, 1104);
            CQ.pop(tl, g, cues[i] - 0.12);
          });
          var out = el("g", {}, svg);
          CQ.tile(out, 540, 1320, 300, 90, "MESSAGES", "cq-dash");
          CQ.cross(out, 682, 1277);
          G.pill(out, 540, 1430, "OUT OF SCOPE", { align: "mid", size: 28, outline: true });
          CQ.pop(tl, out, C.outof - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
