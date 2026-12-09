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
          // WebSockets: one connection, both sides send anytime. Best for chat and games.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var e = RT.ends(svg);
          var pipe = el("g", {}, svg);
          el("rect", { x: 270, y: 1110, width: 540, height: 70, rx: 35, class: "card-fg" }, pipe);
          K.txt(pipe, 540, 1080, "ONE CONNECTION", "lab-fg mid sm");
          K.pop(tl, pipe, C.connection - 0.15);
          [[0, 1], [0.35, -1], [0.8, 1], [1.1, -1]].forEach(function (d) {
            var pk = K.packet(svg, 22);
            var a = d[1] > 0 ? [780, 1135] : [300, 1135], b = d[1] > 0 ? [300, 1135] : [780, 1135];
            K.travel(tl, pk, a, b, C.both + d[0], 0.7);
          });
          K.popIn(tl, G.pill(svg, 540, 1330, "BEST FOR CHAT · GAMES", { align: "mid", size: 28, h: 52 }), C.chat - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
