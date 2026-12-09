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
          // Hook (and the cover): the home screen needs data from five places; REST makes five calls, GraphQL makes one.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var ph = K.phone(svg, 200, 1220, "HOME SCREEN", 1.1);
          var r = el("g", {}, svg);
          RG.calls(r, 300, 520, 1130, 5, 26);
          K.txt(r, 560, 1140, "REST: 5 CALLS", "lab-fg");
          var q = el("g", {}, svg);
          RG.calls(q, 300, 520, 1300, 1, 30);
          K.txt(q, 560, 1310, "GRAPHQL: 1 CALL", "lab-fg");
          K.punch(tl, r, C.rest - 0.05, 1.04);
          K.punch(tl, q, C.graphql - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
