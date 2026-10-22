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
          // The app drops a ticket on a queue and replies to the user right away.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), mv = el("g", {}, svg);
          el("path", { d: "M222 1250H290", class: "ln" }, lines);
          el("path", { d: "M430 1250H480", class: "ln" }, lines);
          var ph = QU.phone(top, 170, 1250, 100, 170, []);
          QU.card(top, 360, 1250, 140, 92, "APP");
          QU.rail(top, 480, 940, 1250);
          var t = QU.ticket(mv, 0, 0);
          tl.set(t, { x: 360, y: 1250, opacity: 0 }, 0);
          tl.fromTo(t, { opacity: 0 }, { opacity: 1, duration: 0.15, immediateRender: false }, C.ticket - 0.15);
          QU.move(tl, t, [360, 1250], [880, 1250], C.ticket - 0.1, 0.6);
          var ok = QU.check(svg, 0, 0, 20);
          tl.set(ok, { x: 360, y: 1190, opacity: 0 }, 0);
          tl.fromTo(ok, { opacity: 0 }, { opacity: 1, duration: 0.15, immediateRender: false }, C.replies - 0.1);
          QU.move(tl, ok, [360, 1190], [170, 1235], C.replies - 0.05, 0.5);
          var placed = el("text", { x: 170, y: 1385, class: "lab-fg mid" }, svg);
          placed.textContent = "PLACED";
          QU.pop(tl, placed, C.away - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
