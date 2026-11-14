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
          // Hook (and the cover): one bad regex broke Cloudflare for 27 minutes.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var rule = K.sheet(svg, 190, 1020, 700, [{ t: "WAF RULE · REGEX", c: "lab-fg" }, { t: ".*(?:.*=.*)", c: "k-code" }], { lh: 56 });
          var e = el("g", {}, svg);
          K.browser(e, 540, 1300, 420, 190, null);
          K.txt(e, 540, 1330, "502", "k-big");
          K.txt(svg, 150, 1462, "JUL 2, 2019", "lab-fg");
          G.pill(svg, 930, 1453, "27 MINUTES DOWN", { align: "end", size: 24, h: 40 });
          K.punch(tl, rule, C.regex - 0.05, 1.04);
          K.punch(tl, e, C.broke - 0.05, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
