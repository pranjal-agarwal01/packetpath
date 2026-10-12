<!doctype html>
<html>
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .win { fill: #0b0b0b; stroke: #f2f2f0; stroke-width: 3; }
        .addr { fill: none; stroke: #4a4a48; stroke-width: 2.4; }
        .blk { fill: #f2f2f0; }
        .blk2 { fill: #3c3c3a; }
        .txt { stroke: #8c8c8a; stroke-width: 7; stroke-linecap: round; }
      </style>
      <div id="root" data-composition-id="__ID__" data-width="1080" data-height="1920">
        <div id="__ID__-pw" class="pw"><svg id="__ID__-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"></svg></div>
      </div>
      <script>
        /*__LIB__*/
        /*__CUES__*/
        (function () {
          // One picture: an empty browser window gets painted in, top to bottom.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var win = el("g", {}, svg);
          el("rect", { x: 200, y: 990, width: 680, height: 470, rx: 16, class: "win" }, win);
          el("rect", { x: 236, y: 1014, width: 608, height: 40, rx: 20, class: "addr" }, win);
          tl.fromTo(win, { opacity: 0 }, { opacity: 1, duration: 0.4 }, 0.12);

          var paint = [
            el("rect", { x: 236, y: 1084, width: 608, height: 70, rx: 8, class: "blk" }, svg),
            el("rect", { x: 236, y: 1178, width: 280, height: 240, rx: 8, class: "blk2" }, svg),
            el("path", { d: "M548 1196H840", class: "txt" }, svg),
            el("path", { d: "M548 1240H800", class: "txt" }, svg),
            el("path", { d: "M548 1284H830", class: "txt" }, svg),
            el("path", { d: "M548 1328H760", class: "txt" }, svg),
          ];
          paint.forEach(function (n, i) {
            tl.fromTo(n, { opacity: 0 }, { opacity: 1, duration: 0.2, ease: "power1.out" }, C.paints - 0.1 + i * 0.12);
          });

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
