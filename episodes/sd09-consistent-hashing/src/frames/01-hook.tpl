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
          // Hook (and the cover): keys wired to four cache servers by hash mod N; a fifth arrives and 8 of 10 keys move.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg);
          // hash values chosen so that exactly 8 of the 10 keys change server going from mod 4 to mod 5
          var H = [7, 12, 3, 18, 25, 9, 14, 21, 30, 16], KY = 1120;
          [0, 1, 2, 3].forEach(function (k) { CH.server(top, k); });
          var nw = CH.server(top, 4, "dead"), on = CH.server(top, 4);
          on.setAttribute("opacity", 0);
          H.forEach(function (h, i) {
            var x = 200 + i * 75, a = h % 4, b = h % 5;
            var old = CH.wireTo(lines, x, KY, a);
            var d = CH.dot(top, x, KY), lit = CH.dot(top, x, KY, "kdot-on");
            lit.setAttribute("opacity", 0);
            if (a === b) return;
            var nu = CH.wireTo(lines, x, KY, b, "ln-fg");
            nu.setAttribute("opacity", 0);
            CH.hide(tl, old, C.eighty - 0.1 + i * 0.04, 0.2);
            CH.show(tl, nu, C.eighty + i * 0.04, 0.25);
            CH.show(tl, lit, C.eighty + i * 0.04, 0.2);
          });
          CH.show(tl, on, C.server - 0.1, 0.3);
          CH.hide(tl, nw, C.server - 0.1, 0.3);
          var pct = G.pill(svg, 540, 1050, "80% OF KEYS MOVE", { align: "mid", size: 28 });
          CH.pop(tl, pct, C.eighty - 0.05);
          var rg = G.pill(svg, 540, 1478, "UNLESS: A RING", { align: "mid", size: 28, outline: true });
          CH.pop(tl, rg, C.ring - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
