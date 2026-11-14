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
          // Fix one: a lock. The first request rebuilds it. The rest wait, or get the old value.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lk = K.lock(svg, 470, 1170, 1.3);
          K.popIn(tl, lk, C.lock - 0.1);
          var first = el("g", {}, svg);
          el("circle", { cx: 160, cy: 1170, r: 12, class: "fg" }, first);
          K.arrow(first, [190, 1170], [400, 1170]);
          K.arrow(first, [540, 1170], [720, 1170]);
          K.db(first, 820, 1110, 70, 100, "DATABASE");
          K.txt(first, 300, 1140, "FIRST", "lab-fg mid sm");
          K.pop(tl, first, C.first - 0.2);
          var rest = el("g", {}, svg);
          [0, 1, 2, 3, 4].forEach(function (k) { el("circle", { cx: 160 + k * 50, cy: 1330, r: 10, class: "fg" }, rest); });
          K.txt(rest, 260, 1400, "THE REST WAIT", "lab-fg mid sm");
          K.pop(tl, rest, C.rest - 0.2);
          K.pop(tl, G.pill(svg, 720, 1350, "OR GET THE OLD VALUE", { align: "mid", size: 24, h: 44, outline: true }), C.old - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
