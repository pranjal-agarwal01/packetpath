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
          // The catch: every open line holds server memory, so plan for many long-lived connections.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var s = K.server(svg, 820, 1160, 130, "SERVER");
          var lines = el("g", {}, svg);
          for (var i = 0; i < 7; i++) {
            var y = 1040 + i * 50;
            K.seg(lines, [150, y], [720, 1210], "ws-thin");
            el("circle", { cx: 150, cy: y, r: 9, class: "fg" }, lines);
          }
          K.pop(tl, lines, C.open - 0.2);
          var mem = el("g", {}, svg);
          K.txt(mem, 820, 1400, "MEMORY", "lab mid sm");
          var m = K.meter(mem, 700, 1430, 240, 0.15);
          tl.fromTo(m.fill, { attr: { d: "M700 1430H736" } }, { attr: { d: "M700 1430H910" }, duration: 1.2, ease: "power1.out", immediateRender: false }, K.at(C.memory));
          K.pop(tl, mem, C.memory - 0.2);
          K.pop(tl, G.pill(svg, 380, 1490, "PLAN FOR MANY", { align: "mid", size: 26, h: 46, outline: true }), C.many - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
