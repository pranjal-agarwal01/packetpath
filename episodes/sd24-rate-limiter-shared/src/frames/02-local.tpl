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
          // Each server keeps its own count and only sees the requests that land on it.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var n = RS.net(top, lines, "cards", ["0 / 100", "1 / 100", "2 / 100", "3 / 100"]);
          RS.note(svg, RS.CX + RS.CW / 2, 1418, "end");
          // requests land on one server, then the other; each card counts only its own
          var t0 = Math.max(0.2, C.each - 0.1), gap = Math.max(0.4, (C.land - t0) / 6), d = 0.5;
          for (var i = 0; i < 6; i++) {
            var at = t0 + i * gap;
            RS.travel(tl, req, RS.cliGo(i % 2), [[RS.srvIn(i % 2), d]], at);
            RS.tick(tl, n.cards[i % 2], Math.floor(i / 2), at + d);
          }
          var share = G.pill(svg, 540, 1478, "EACH SEES ONLY ITS SHARE", { align: "mid", size: 28 });
          RS.pop(tl, share, C.only - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
