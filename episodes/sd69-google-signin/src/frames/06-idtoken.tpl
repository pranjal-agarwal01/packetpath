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
          // Google signs the ID token, which says who you are. The app checks it.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var sh = K.sheet(svg, 230, 1000, 620, [{ t: "ID TOKEN", c: "lab-fg" }, { t: "name   YOU" },
            { t: "email  you@example.com" }, { t: "signed GOOGLE" }]);
          K.pop(tl, sh, C.id - 0.15);
          var ok = el("g", {}, svg);
          K.check(ok, 420, 1330, 26);
          K.txt(ok, 465, 1341, "THE APP CHECKS IT", "lab-fg");
          K.pop(tl, ok, C.checks - 0.15);
          K.punch(tl, sh, C.who - 0.05, 1.04);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
