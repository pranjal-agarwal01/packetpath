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
          // Your friend's phone is offline, so the server holds the encrypted message and waits.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), mv = el("g", {}, svg);
          var rt = WA.routes(lines);
          WA.server(top);
          WA.phone(top, WA.YOU, "YOU");

          var fr = WA.phone(top, WA.FRIEND, "FRIEND"), off = WA.phone(top, WA.FRIEND, "FRIEND", "off");
          off.setAttribute("opacity", 0);
          var e = WA.envelope(mv, 1);
          e.setAttribute("transform", "translate(" + WA.SRV[0] + " " + (WA.SRV[1] - 30) + ")");
          WA.ticks(svg, 1, "SENT", false);
          WA.show(tl, off, C.offline - 0.1, 0.35);
          var ol = G.pill(svg, WA.FRIEND[0], 1060, "OFFLINE", { align: "mid", size: 26, outline: true });
          WA.pop(tl, ol, C.offline);
          var held = G.pill(svg, 540, 1258, "HELD, ENCRYPTED", { align: "mid", size: 26 });
          WA.pop(tl, held, C.holds - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
