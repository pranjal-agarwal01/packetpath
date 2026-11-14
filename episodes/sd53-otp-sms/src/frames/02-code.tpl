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
          // First, the server makes a random code, saves a hash of it, and starts a short timer.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var srv = K.server(svg, 220, 1150, 110, "SERVER");
          var code = G.pill(svg, 540, 1110, "482 913", { align: "mid", size: 40, h: 70 });
          K.popIn(tl, code, C.random - 0.1);
          var h = el("g", {}, svg);
          K.card(h, 540, 1260, 380, 76, null, { lit: true });
          K.txt(h, 540, 1272, "SAVED: HASH(CODE)", "k-code mid");
          K.pop(tl, h, C.hash - 0.15);
          var t = el("g", {}, svg);
          el("circle", { cx: 885, cy: 1180, r: 60, class: "ring" }, t);
          K.seg(t, [885, 1180], [885, 1138], "ln-fg");
          K.seg(t, [885, 1180], [915, 1180], "ln-fg");
          K.txt(t, 885, 1290, "SHORT TIMER", "lab-fg mid");
          K.pop(tl, t, C.timer - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
