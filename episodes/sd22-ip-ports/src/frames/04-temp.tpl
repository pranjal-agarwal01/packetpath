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
          // Your side needs a port too: your computer picks a temporary one for each connection.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg);
          var lap = PT.laptop(top, PT.LX, PT.LY, { dim: [false, true, true] });
          PT.server(top);
          PT.srvPort(top);
          var slot = PT.slot(svg, 0);
          PT.pop(tl, slot, C.port - 0.12);
          var pick = PT.chip(svg, 540, 1035, "PICKED BY YOUR COMPUTER", { align: "mid", size: 28, h: 50, cls: "nc-o" });
          PT.pop(tl, pick, C.computer - 0.12);
          var mine = PT.portChip(svg, 0, ":51734");
          mine.querySelector("text").setAttribute("data-layout-allow-overlap", "");
          tl.fromTo(slot, { opacity: 1 }, { opacity: 0, duration: 0.15, immediateRender: false }, C.temporary - 0.12);
          PT.popIn(tl, mine, C.temporary - 0.12);
          // the port number is an example: the note sits on the browser's row, just outside the laptop
          var ex = el("text", { x: PT.LX + PT.SW + 18, y: PT.ROWY - 18, class: "pnote" }, svg);
          ex.textContent = "(EXAMPLE)";
          PT.pop(tl, ex, C.temporary);
          var line = PT.link(lines);
          G.draw(tl, line, C.connection - 0.2, 0.4);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
