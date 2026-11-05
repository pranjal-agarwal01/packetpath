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
          // Four twenty-nine: too many requests. You've hit a rate limit, so slow down and try later.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          SC.big(svg, "429");
          K.popIn(tl, SC.answer(svg, "TOO MANY REQUESTS"), C.too - 0.12);
          var lim = el("g", {}, svg);
          K.meter(lim, 330, 1330, 420, 1);
          el("path", { d: "M750 1300V1360", class: "ln-fg" }, lim);
          K.txt(lim, 750, 1290, "LIMIT", "lab-fg mid sm");
          K.pop(tl, lim, C.limit - 0.15);
          K.pop(tl, K.txt(svg, 540, 1430, "SLOW DOWN, TRY LATER", "lab-fg mid"), C.slow - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
