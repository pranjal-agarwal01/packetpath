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
          // So big feeds often mix both: push for most, pull for celebrities.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var a = el("g", {}, svg);
          K.card(a, 320, 1150, 320, 120, "PUSH", { lit: true, size: 40 });
          K.txt(a, 320, 1260, "MOST ACCOUNTS", "lab-fg mid");
          K.pop(tl, a, C.push - 0.2);
          var b = el("g", {}, svg);
          K.card(b, 760, 1150, 320, 120, "PULL", { lit: true, size: 40 });
          K.txt(b, 760, 1260, "CELEBRITIES", "lab-fg mid");
          K.pop(tl, b, C.pull - 0.2);
          K.popIn(tl, G.pill(svg, 540, 1400, "HYBRID FEED", { align: "mid", size: 30, h: 54, outline: true }), C.both - 0.12);
          K.txt(svg, 930, 1478, "SIMPLIFIED", "lab end sm");
          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
