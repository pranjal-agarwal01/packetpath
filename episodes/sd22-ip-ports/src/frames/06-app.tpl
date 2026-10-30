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
          // A reply arrives tagged with your port; the computer reads it and hands the data to that app.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), mv = el("g", {}, svg);
          var lap = PT.laptop(top, PT.LX, PT.LY, { dim: [false, true, true] });
          var T = lap.tiles;
          PT.server(top);
          PT.srvPort(top);
          PT.link(lines);
          var mine = PT.portChip(T[0], 0, ":51734");
          PT.portChip(T[1], 1, ":52611", "nc-o");
          PT.portChip(T[2], 2, ":50388", "nc-o");
          // the reply rides the connection from the server to your laptop, its port on a tag
          var pk = PT.parcel(mv, ":51734");
          var t0 = Math.max(0.05, C.reply - 0.45), x0 = PT.SPX - PT.PW - 30, x1 = PT.LX + PT.SW + 64;
          tl.fromTo(pk, { x: x0, y: PT.ROWY, opacity: 0 }, { opacity: 1, duration: 0.12, immediateRender: false }, t0);
          tl.fromTo(pk, { x: x0, y: PT.ROWY }, { x: x1, y: PT.ROWY, duration: 0.7, ease: "power2.inOut", immediateRender: false }, t0);
          // the computer reads the port: the tag and the browser's port match
          PT.pulse(tl, pk.tag, C.port - 0.1, 1.15);
          PT.pulse(tl, mine, C.port - 0.1, 1.15);
          // and hands the data to that app
          tl.fromTo(pk, { x: x1, opacity: 1 }, { x: x1 - 40, opacity: 0, duration: 0.3, ease: "power2.in", immediateRender: false }, C.hands - 0.1);
          tl.fromTo(T[0].lit, { opacity: 0 }, { opacity: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, C.hands + 0.05);
          PT.pulse(tl, T[0], C.app - 0.05, 1.04);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
