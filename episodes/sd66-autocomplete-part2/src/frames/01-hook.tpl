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
          // Hook (and the cover): don't search the trie per keystroke; store the top five answers.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var b = AC.box(svg, 540, 1050, 640, "sys");
          var list = K.sheet(svg, 220, 1110, 640, [{ t: "system design", c: "k-code" }, { t: "system of equations", c: "k-code-d" },
            { t: "sysadmin", c: "k-code-d" }, { t: "syscall", c: "k-code-d" }, { t: "systole", c: "k-code-d" }], { lh: 44 });
          var top = G.pill(svg, 540, 1450, "TOP 5, STORED AHEAD", { align: "mid", size: 28, h: 50 });
          K.punch(tl, b, C.keystroke - 0.05, 1.04);
          K.punch(tl, top, C.five - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
