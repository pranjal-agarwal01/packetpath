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
          // But behind a home router, your laptop doesn't know its public address.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lp = K.laptop(svg, 200, 1180, "YOU", 0.8);
          K.txt(svg, 200, 1320, "192.168.1.5", "k-code-d mid", 26);
          var r = VC.router(svg, 540, 1200, "HOME ROUTER");
          K.pop(tl, r, C.router - 0.25);
          var cl = K.cloud(svg, 860, 1180, "INTERNET", 0.9);
          K.seg(svg, [300, 1200], [460, 1200], "ln");
          K.seg(svg, [620, 1200], [770, 1200], "ln");
          var q = el("g", {}, svg);
          K.qmark(q, 860, 1330, 26);
          K.txt(q, 860, 1410, "PUBLIC ADDRESS?", "lab-fg mid");
          K.pop(tl, q, C.public - 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
