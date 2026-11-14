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
          // July 2nd, 2019. An engineer deployed a small firewall rule change to catch cross-site scripting.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.person(svg, 200, 1130, 0.9);
          var r = el("g", {}, svg);
          K.card(r, 600, 1130, 520, 130, null, { lit: true });
          K.txt(r, 600, 1115, "FIREWALL (WAF) RULE", "lab-fg mid");
          K.txt(r, 600, 1160, "A SMALL CHANGE", "lab mid sm");
          K.pop(tl, r, C.firewall - 0.25);
          var x = G.pill(svg, 600, 1330, "CATCH CROSS-SITE SCRIPTING (XSS)", { align: "mid", size: 24, h: 44, outline: true });
          K.pop(tl, x, C.scripting - 0.3);
          K.txt(svg, 150, 1462, "13:42 UTC", "lab-fg");

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
