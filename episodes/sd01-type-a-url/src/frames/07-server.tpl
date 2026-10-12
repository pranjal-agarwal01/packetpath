<!doctype html>
<html>
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .page { fill: #0b0b0b; stroke: #f2f2f0; stroke-width: 3; }
        .bar { fill: #f2f2f0; }
        .txt { stroke: #8c8c8a; stroke-width: 6; stroke-linecap: round; }
      </style>
      <div id="root" data-composition-id="__ID__" data-width="1080" data-height="1920">
        <div id="__ID__-pw" class="pw"><svg id="__ID__-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"></svg></div>
      </div>
      <script>
        /*__LIB__*/
        /*__CUES__*/
        (function () {
          // One picture: the server builds a page, then sends it back.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var P = G.iso({ ox: 360, oy: 1340, k: 1 });
          var srv = el("g", {}, svg);
          G.wire(srv, G.box(P, [-80, 0, -80], [160, 150, 160]));
          el("text", { x: 360, y: 1470, class: "lab-fg mid" }, srv).textContent = "SERVER";
          tl.fromTo(srv, { opacity: 0 }, { opacity: 1, duration: 0.4 }, 0.12);

          // the page it builds, line by line
          var page = el("g", {}, svg);
          el("rect", { x: 600, y: 1060, width: 260, height: 330, rx: 12, class: "page" }, page);
          var parts = [el("rect", { x: 624, y: 1086, width: 212, height: 36, rx: 6, class: "bar" }, page)];
          [1160, 1200, 1240, 1280, 1320].forEach(function (y, i) {
            parts.push(el("path", { d: "M630 " + y + "H" + (i % 2 ? 790 : 830), class: "txt" }, page));
          });
          tl.fromTo(page, { opacity: 0 }, { opacity: 1, duration: 0.3 }, C.builds - 0.1);
          parts.forEach(function (n, i) {
            tl.fromTo(n, { opacity: 0 }, { opacity: 1, duration: 0.15 }, C.builds + i * 0.1);
          });

          // sent back
          var ok = G.pill(svg, 730, 1440, "200 OK", { align: "mid", size: 30 });
          tl.fromTo(ok, { opacity: 0 }, { opacity: 1, duration: 0.3 }, C.sends - 0.1);
          tl.fromTo([page, ok], { x: 0, opacity: 1 }, { x: 320, opacity: 0, duration: 0.6, ease: "power2.in", immediateRender: false }, C.back + 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
