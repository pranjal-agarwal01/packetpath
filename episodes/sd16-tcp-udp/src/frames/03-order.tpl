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
          // Packets arrive out of order (1, 3, 2); the receiver puts them back in line.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg), pk = el("g", {}, svg);
          TU.net(top);
          TU.slots(top, 3);
          var p1 = TU.pkt(pk, 1), p3 = TU.pkt(pk, 3), p2 = TU.pkt(pk, 2);
          TU.send(tl, p1, 0, C.arrive - 0.2, 0.8);
          TU.send(tl, p3, 1, C.arrive + 0.15, 0.8);
          TU.send(tl, p2, 2, C.order - 0.1, 0.8);
          var fix = G.pill(svg, 540, 1110, "PUT BACK IN ORDER", { align: "mid", size: 30, h: 54 });
          TU.pop(tl, fix, C.puts - 0.1);
          // the swap: 3 and 2 trade places
          var S = TU.SLOTS, Y = TU.SLOT_Y;
          tl.fromTo(p3, { x: S[1], y: Y }, { x: S[2], y: Y, duration: 0.5, ease: "power2.inOut", immediateRender: false }, C.line - 0.45);
          tl.fromTo(p2, { x: S[2], y: Y }, { x: S[1], y: Y, duration: 0.5, ease: "power2.inOut", immediateRender: false }, C.line - 0.45);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
