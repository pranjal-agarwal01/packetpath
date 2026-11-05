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
          // First, SPF: your bank lists in DNS which servers may send its mail.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var r = MA.rec(svg, 170, 1030, 740, "SPF RECORD · bank.example", "v=spf1 ip4:203.0.113.0/24 -all");
          K.pop(tl, r.rows[1], C.lists - 0.15);
          var srv = el("g", {}, svg);
          [380, 540, 700].forEach(function (x) { K.server(srv, x, 1290, 64, null); });
          K.txt(srv, 540, 1430, "ALLOWED TO SEND", "lab-fg mid");
          K.pop(tl, srv, C.servers - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
