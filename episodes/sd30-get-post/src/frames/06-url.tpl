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
          // GET also puts its data in the URL, which lands in logs and history.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var bar = el("g", {}, svg);
          el("rect", { x: 150, y: 1040, width: 780, height: 80, rx: 40, class: "card-fg" }, bar);
          K.txt(bar, 190, 1092, "example.com/?email=ana@example.com", "k-code");
          K.punch(tl, bar, C.url - 0.05, 1.03);
          var logs = el("g", {}, svg), hist = el("g", {}, svg);
          K.sheet(logs, 150, 1200, 370, [{ t: "SERVER LOGS", c: "lab-fg" }, { t: "?email=ana@...", c: "k-code-d" }], { lh: 56 });
          K.sheet(hist, 560, 1200, 370, [{ t: "HISTORY", c: "lab-fg" }, { t: "?email=ana@...", c: "k-code-d" }], { lh: 56 });
          K.pop(tl, logs, C.logs - 0.15);
          K.pop(tl, hist, C.history - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
