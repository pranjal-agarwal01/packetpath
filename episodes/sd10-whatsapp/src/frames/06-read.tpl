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
          // They open the chat; a read receipt comes back and the ticks turn blue.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), mv = el("g", {}, svg);
          var rt = WA.routes(lines);
          WA.server(top);
          WA.phone(top, WA.YOU, "YOU");

          WA.phone(top, WA.FRIEND, "FRIEND");
          var e = WA.envelope(mv, 1);
          e.setAttribute("transform", "translate(" + WA.FRIEND[0] + " " + WA.FRIEND[1] + ")");
          var b = WA.bubble(top, WA.FRIEND[0], WA.FRIEND[1]);
          b.setAttribute("opacity", 0);
          WA.hide(tl, e, C.open - 0.05, 0.2);
          WA.show(tl, b, C.open + 0.1, 0.3);
          var r = el("g", { opacity: 0 }, mv), ri = el("g", {}, r);
          el("circle", { r: 18, class: "chk-c" }, ri);
          el("path", { d: "M-7 0.5L-2 5.5L7.5 -5", class: "chk-m" }, ri);
          WA.travel(tl, r, WA.FRIEND, [[[WA.SRV[0], WA.SRV[1] - 30], 0.6], [WA.YOU, 0.6]], C.receipt - 0.1);
          WA.hide(tl, r, C.receipt + 1.15, 0.15);
          var t2 = WA.ticks(svg, 2, "DELIVERED", false), t3 = WA.ticks(svg, 2, "READ", true);
          t3.setAttribute("opacity", 0);
          WA.hide(tl, t2, C.blue - 0.25, 0.15);
          WA.pop(tl, t3, C.blue - 0.1);
          var blue = G.pill(svg, 540, 1478, "TWO BLUE TICKS", { align: "mid", size: 26 });
          WA.pop(tl, blue, C.blue);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
