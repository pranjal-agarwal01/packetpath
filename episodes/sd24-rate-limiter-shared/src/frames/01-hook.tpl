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
          // Hook (and the cover): one client, two servers, each with its own LIMIT 100 counter: twice the limit.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg);
          var n = RS.net(top, lines, "cards", ["LIMIT 100"]);
          RS.note(svg, RS.CX + RS.CW / 2, 1418, "end");
          G.pill(svg, 540, 1040, "RATE LIMITER · PART 2", { align: "mid", size: 24, h: 40, outline: true });
          var dbl = G.pill(svg, 540, 1478, "2 SERVERS = 2× THE LIMIT", { align: "mid", size: 30, h: 54 });
          RS.pulse(tl, n.srv, C.two - 0.05, 1.12);
          RS.pulse(tl, dbl, C.double - 0.05, 1.08);
          RS.pulse(tl, n.cards, Math.min(C.counter - 0.1, C.out - 0.8), 1.08);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
