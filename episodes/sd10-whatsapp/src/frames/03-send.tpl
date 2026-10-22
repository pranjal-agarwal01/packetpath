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
          // It goes up the connection your app keeps open to the server. One grey tick: sent.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), mv = el("g", {}, svg);
          var rt = WA.routes(lines);
          WA.server(top);
          WA.phone(top, WA.YOU, "YOU");

          WA.phone(top, WA.FRIEND, "FRIEND");
          var con = el("path", { d: "M250 1190L470 1120", class: "ln-fg", opacity: 0 }, lines);
          WA.show(tl, con, C.connection - 0.1, 0.3);
          var e = WA.envelope(mv, 1);
          e.setAttribute("opacity", 0);
          WA.travel(tl, e, WA.YOU, [[[WA.SRV[0], WA.SRV[1] - 30], 0.8]], C.connection);
          var t1 = WA.ticks(svg, 1, "SENT", false);
          WA.pop(tl, t1, C.tick - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
