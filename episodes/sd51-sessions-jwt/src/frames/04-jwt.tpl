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
          // A JWT carries the data itself: your user ID and an expiry time, signed by the server.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var t = JW.token(svg, 540, 1070, 700, true);
          var labs = el("g", {}, svg);
          [[260, "HEADER"], [540, "DATA"], [820, "SIGNATURE"]].forEach(function (r) { K.txt(labs, r[0], 1078, r[1], "lab-fg mid", 19); });
          var data = K.sheet(svg, 280, 1170, 520, [{ t: "sub: user 4821", c: "k-code" }, { t: "exp: in 15 min", c: "k-code" }], { lh: 54 });
          K.pop(tl, data, C.user - 0.15);
          K.reveal(tl, data.rows[1], C.expiry - 0.1);
          var sg = el("g", {}, svg);
          K.key(sg, 380, 1400, 1);
          K.txt(sg, 450, 1410, "SIGNED BY THE SERVER", "lab-fg");
          K.pop(tl, sg, C.signed - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
