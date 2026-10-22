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
          // Their phone reconnects, the server passes the message down. Two grey ticks: delivered.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), mv = el("g", {}, svg);
          var rt = WA.routes(lines);
          WA.server(top);
          WA.phone(top, WA.YOU, "YOU");

          var off = WA.phone(top, WA.FRIEND, "FRIEND", "off"), on = WA.phone(top, WA.FRIEND, "FRIEND");
          on.setAttribute("opacity", 0);
          WA.show(tl, on, C.reconnects - 0.1, 0.35);
          WA.hide(tl, off, C.reconnects - 0.1, 0.35);
          var e = WA.envelope(mv, 1);
          e.setAttribute("transform", "translate(" + WA.SRV[0] + " " + (WA.SRV[1] - 30) + ")");
          WA.hide(tl, e, C.passes - 0.05, 0.1);
          var e2 = WA.envelope(mv, 1);
          e2.setAttribute("opacity", 0);
          WA.travel(tl, e2, [WA.SRV[0], WA.SRV[1] - 30], [[WA.FRIEND, 0.8]], C.passes - 0.05);
          var t1 = WA.ticks(svg, 1, "SENT", false), t2 = WA.ticks(svg, 2, "DELIVERED", false);
          t2.setAttribute("opacity", 0);
          WA.hide(tl, t1, C.ticks - 0.2, 0.15);
          WA.pop(tl, t2, C.ticks - 0.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
