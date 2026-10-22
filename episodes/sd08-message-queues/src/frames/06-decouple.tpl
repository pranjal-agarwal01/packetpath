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
          // The app never calls the workers directly, so each side scales on its own.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), more = el("g", {}, svg);
          var Y = 1220;
          el("path", { d: "M290 " + Y + "H345M735 " + Y + "H760", class: "ln" }, lines);
          var direct = el("path", { d: "M220 1174C320 1020 760 1020 860 1174", class: "dash", opacity: 0 }, lines);
          QU.card(top, 220, Y, 140, 92, "APP");
          QU.rail(top, 345, 735, Y, false);
          [690, 630, 570, 510].forEach(function (x) { QU.ticket(top, x, Y); });
          el("text", { x: 540, y: Y + 88, class: "lab mid" }, top).textContent = "QUEUE";
          QU.worker(top, 860, Y);
          var cut = QU.cross(svg, 540, 1059);
          tl.fromTo(direct, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.never - 0.1);
          tl.fromTo(cut, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.directly - 0.05);
          // each side grows on its own: another app, another worker
          var a2 = QU.card(more, 220, 1345, 140, 92, "APP");
          var w2 = QU.worker(more, 860, 1345);
          a2.setAttribute("opacity", 0); w2.setAttribute("opacity", 0);
          tl.fromTo(a2, { opacity: 0, y: -30 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out", immediateRender: false }, C.scales - 0.15);
          tl.fromTo(w2, { opacity: 0, y: -30 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out", immediateRender: false }, C.scales + 0.15);
          var own = G.pill(svg, 540, 1462, "EACH SIDE SCALES ON ITS OWN", { align: "mid", size: 28 });
          QU.pop(tl, own, C.own - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
