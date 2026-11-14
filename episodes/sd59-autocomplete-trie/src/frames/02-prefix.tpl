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
          // Autocomplete takes a prefix, like CA, and returns the most popular words that start with it.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var box = K.card(svg, 540, 1080, 560, 86, null, { lit: true });
          K.txt(box, 300, 1092, "ca|", "k-code");
          K.txt(box, 760, 1092, "PREFIX", "lab mid sm");
          K.pop(tl, box, C.prefix - 0.15);
          var sug = K.sheet(svg, 260, 1150, 560, [{ t: "car", c: "k-code" }, { t: "cat", c: "k-code" }, { t: "cake", c: "k-code" }], { lh: 56 });
          K.pop(tl, sug, C.returns - 0.15);
          K.pop(tl, K.txt(svg, 540, 1440, "MOST POPULAR FIRST", "lab-fg mid"), C.popular - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
