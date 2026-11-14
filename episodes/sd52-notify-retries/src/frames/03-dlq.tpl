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
          // After a few tries, it moves to a dead-letter queue, so one bad message never blocks the rest.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.txt(svg, 150, 1080, "QUEUE", "lab-fg");
          var dl = el("g", {}, svg);
          K.card(dl, 455, 1360, 420, 90, null, { lit: true });
          K.txt(dl, 455, 1450, "DEAD-LETTER QUEUE", "lab-fg mid");
          var q = NT.queue(svg, 200, 1150, 9, 85);
          var bad = el("g", {}, svg);
          el("rect", { x: 425, y: 1120, width: 60, height: 60, rx: 8, class: "k-dash" }, bad);
          K.txt(bad, 455, 1160, "!", "lab-fg mid");
          K.pop(tl, dl, C.dead - 0.2);
          tl.fromTo(bad, { y: 0 }, { y: 210, duration: 0.6, ease: "power2.inOut", immediateRender: false }, K.at(C.queue - 0.1));
          var go = K.arrow(svg, [620, 1060], [900, 1060]);
          K.drawArrow(tl, go, C.never - 0.2, 0.4);
          K.reveal(tl, K.txt(svg, 760, 1035, "THE REST KEEP MOVING", "lab mid sm"), C.blocks - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
