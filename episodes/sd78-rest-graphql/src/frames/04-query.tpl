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
          // GraphQL has one endpoint. You ask for exactly the fields you want.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var ep = G.pill(svg, 540, 1050, "POST /graphql", { align: "mid", size: 30, h: 54 });
          K.pop(tl, ep, C.endpoint - 0.2);
          var q = K.sheet(svg, 220, 1130, 640, [{ t: "{ user(id: 7) {", c: "k-code-d" }, { t: "    name", c: "k-code" },
            { t: "    posts { title }", c: "k-code" }, { t: "} }", c: "k-code-d" }], { lh: 52 });
          K.pop(tl, q, C.ask - 0.25);
          K.reveal(tl, K.txt(svg, 540, 1440, "ONLY THE FIELDS YOU NAME", "lab-fg mid"), C.fields - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
