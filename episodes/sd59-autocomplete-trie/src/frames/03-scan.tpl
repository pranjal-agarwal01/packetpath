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
          // Checking every word in a huge list on every keystroke is far too slow.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var rows = ["apple", "banana", "cake", "car", "cat", "dog", "..."].map(function (w) { return { t: w, c: "k-code-d" }; });
          var list = K.sheet(svg, 330, 1020, 420, rows, { lh: 50, dim: true });
          var bar = el("rect", { x: 342, y: 1046, width: 396, height: 44, rx: 6, class: "tr-hi" }, svg);
          tl.fromTo(bar, { y: 0 }, { y: 300, duration: 1.6, ease: "none", immediateRender: false }, K.at(C.checking));
          K.pop(tl, K.txt(svg, 540, 1470, "EVERY WORD, EVERY KEYSTROKE", "lab-fg mid"), C.keystroke - 0.15);
          K.popIn(tl, G.pill(svg, 860, 1250, "TOO SLOW", { align: "mid", size: 26, h: 48 }), C.slow - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
