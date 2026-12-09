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
          // It works out which objects the server is missing.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var mine = el("g", {}, svg);
          K.txt(mine, 330, 1030, "YOURS", "lab-fg mid");
          GP.objs(mine, 330, 1070, [true, true, true, true, true]);
          K.pop(tl, mine, C.works - 0.2);
          var theirs = el("g", {}, svg);
          K.txt(theirs, 750, 1030, "SERVER", "lab-fg mid");
          GP.objs(theirs, 750, 1070, [true, true, true, false, false]);
          K.pop(tl, theirs, C.server - 0.15);
          var m = el("g", {}, svg);
          el("path", { d: "M380 1314H700M380 1386H700", class: "dash" }, m);
          G.pill(m, 540, 1460, "2 MISSING", { align: "mid", size: 30, h: 54 });
          K.pop(tl, m, C.missing - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
