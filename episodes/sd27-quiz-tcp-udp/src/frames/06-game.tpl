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
          // Five: player positions in a fast online game. Old positions are worthless. Usually UDP.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.card(svg, 540, 1170, 620, 260, null, {});
          K.txt(svg, 540, 1080, "ONLINE GAME", "lab mid sm");
          var old = el("g", {}, svg);
          [[330, 1250], [400, 1205], [470, 1180], [545, 1170]].forEach(function (p, k) {
            el("circle", { cx: p[0], cy: p[1], r: 9, class: "dotf", opacity: 0.35 + k * 0.12 }, old);
          });
          var me = el("circle", { cx: 0, cy: 0, r: 16, class: "fg" }, svg);
          tl.fromTo(me, { attr: { cx: 545, cy: 1170 } }, { attr: { cx: 700, cy: 1150 }, duration: 0.9, ease: "power1.inOut" }, K.at(C.positions - 0.2));
          var lab = K.txt(svg, 700, 1110, "NOW", "lab-fg mid sm");
          K.reveal(tl, lab, C.positions + 0.5);
          var ring = el("rect", { x: 305, y: 1145, width: 265, height: 130, rx: 16, class: "k-dash" }, svg);
          ring.setAttribute("style", "fill: none");
          K.reveal(tl, ring, C.old - 0.12);
          K.fade(tl, old, C.worthless - 0.1, 1, 0.25, 0.4);
          K.pop(tl, G.pill(svg, 438, 1335, "OLD = WORTHLESS", { align: "mid", size: 24, h: 44, outline: true }), C.worthless - 0.12);
          K.popIn(tl, QT.answer(svg, "USUALLY UDP"), C.udp - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
