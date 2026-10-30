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
          // With a limit of 100 (an example), one user gets 100 through each server: 200 in all.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var n = RS.net(top, lines, "cards", ["0 / 100", "100 / 100"]);
          RS.note(svg, RS.CX + RS.CW / 2, 1418, "end");
          RS.pulse(tl, n.cards, C.hundred - 0.1, 1.06);
          // one user's requests stream to both servers; both cards fill to the limit
          var t0 = C.user - 0.2;
          for (var i = 0; i < 6; i++) RS.travel(tl, req, RS.cliGo(i % 2), [[RS.srvIn(i % 2), 0.45]], t0 + i * 0.13);
          n.cards.forEach(function (c) { RS.tick(tl, c, 0, C.hundred2 - 0.1); });
          var got = G.pill(svg, 540, 1478, "200 GOT THROUGH · LIMIT 100", { align: "mid", size: 28 });
          RS.pop(tl, got, C.through - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
