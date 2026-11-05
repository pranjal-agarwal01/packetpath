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
          // POST sends something for the server to act on: a form, a payment, a new comment.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var srv = K.server(svg, 540, 1140, 90, "SERVER ACTS");
          K.pop(tl, G.pill(svg, 540, 1020, "POST", { align: "mid", size: 30, h: 50 }), C.post - 0.15);
          [[C.form, "FORM", 270], [C.payment, "PAYMENT", 540], [C.comment, "NEW COMMENT", 810]].forEach(function (r) {
            var g = el("g", {}, svg);
            K.page(g, r[2], 1350, { w: 90, h: 110, lit: true });
            K.txt(g, r[2], 1452, r[1], "lab-fg mid sm");
            K.pop(tl, g, r[0] - 0.15);
          });
          K.light(tl, srv, C.act - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
