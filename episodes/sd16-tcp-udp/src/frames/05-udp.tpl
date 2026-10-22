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
          // UDP skips all of that: no connection, no numbers, no resend. It just fires packets.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg), pk = el("g", {}, svg), fx = el("g", {}, svg);
          TU.net(top);
          var none = G.pill(svg, 540, 1110, "NO CONNECTION · NO RESEND", { align: "mid", size: 30, h: 54 });
          TU.pop(tl, none, C.no - 0.1);
          // a quick stream of plain packets; the third one is lost and simply gone
          for (var k = 0; k < 6; k++) {
            var c = TU.cube(pk), t = C.fires - 0.25 + k * 0.17;
            if (k === 2) { TU.lose(tl, fx, c, t, 0.35); continue; }
            tl.fromTo(c, { x: TU.WX0, y: TU.WY - 12, opacity: 0 }, { opacity: 1, duration: 0.06, immediateRender: false }, t);
            tl.fromTo(c, { x: TU.WX0, y: TU.WY - 12 }, { x: 810, y: TU.WY - 12, duration: 0.6, ease: "power1.in", immediateRender: false }, t);
            tl.fromTo(c, { opacity: 1 }, { opacity: 0, duration: 0.08, immediateRender: false }, t + 0.56);
          }
          var gone = G.pill(svg, 540, 1462, "LOST? GONE.", { align: "mid", size: 28, outline: true });
          TU.pop(tl, gone, C.fires + 0.45);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
