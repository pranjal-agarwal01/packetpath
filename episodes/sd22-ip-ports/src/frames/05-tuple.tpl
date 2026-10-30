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
          // Each connection is four numbers: your IP and port, the server's IP and port.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg);
          PT.laptop(top, PT.LX, PT.LY, { dim: [false, true, true] });
          PT.server(top);
          PT.link(lines);
          var p = PT.portXY(0);
          var n1 = PT.num(svg, PT.LX + PT.SW / 2, 1418, "IP 192.0.2.10", { align: "mid", size: 26, h: 44 });
          var n2 = PT.num(svg, p[0], p[1], ":51734", { align: "end", size: 24, h: 38, pad: 12 });
          var n3 = PT.num(svg, PT.SX, 1418, "IP 203.0.113.7", { align: "mid", size: 26, h: 44 });
          var n4 = PT.num(svg, PT.SPX, PT.ROWY, ":443", { align: "end", size: 24, h: 38, pad: 12 });
          var four = PT.chip(svg, 540, 1035, "4 NUMBERS = 1 CONNECTION", { align: "mid", size: 28, h: 50, cls: "nc-o" });
          PT.pop(tl, four, C.four - 0.12);
          PT.light(tl, n1, C.your - 0.1);
          PT.light(tl, n2, C.port - 0.1);
          PT.light(tl, n3, C.servers - 0.1);
          PT.light(tl, n4, C.port2 - 0.1);
          var ex = el("text", { x: 540, y: 1494, class: "pnote mid" }, svg);
          ex.textContent = "EXAMPLE NUMBERS";

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
