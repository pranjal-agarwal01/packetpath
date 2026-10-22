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
          // Hook (and the cover): packet 2 is lost on the wire; TCP will never skip it.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg);
          TU.net(top);
          TU.pkt(top, 1, 380, TU.WY);
          var lost = TU.pkt(top, 2, 540, TU.WY + 74);
          lost.setAttribute("opacity", 0.45);
          var x = TU.cross(top, 540, TU.WY - 52);
          x.setAttribute("opacity", 1);
          TU.pkt(top, 3, 700, TU.WY);
          var rule = G.pill(svg, 540, 1110, "TCP: NEVER SKIPS IT", { align: "mid", size: 30, h: 54 });
          TU.pulse(tl, rule, C.never - 0.05);
          TU.pulse(tl, x, C.lost - 0.05, 1.3);
          var call = G.pill(svg, 540, 1462, "VIDEO CALL → USUALLY UDP", { align: "mid", size: 28, outline: true });
          TU.pop(tl, call, C.video - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
