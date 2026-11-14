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
          // Every service calls one notification API with who, what, and which channels.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var svc = el("g", {}, svg);
          [["ORDERS", 1030], ["CHAT", 1150], ["LOGIN", 1270]].forEach(function (r) {
            K.card(svc, 200, r[1], 200, 80, r[0], { size: 24 });
            K.arrow(svc, [305, r[1]], [520, 1150]);
          });
          var api = K.card(svg, 680, 1150, 300, 110, "NOTIFY API", { lit: true, size: 30 });
          K.pop(tl, svc, C.service - 0.2);
          K.pop(tl, api, C.notification - 0.15);
          var req = K.sheet(svg, 250, 1340, 580, [{ t: "who:      user 42", c: "k-code" }, { t: "what:     order shipped", c: "k-code-d" },
            { t: "channels: push, email", c: "k-code-d" }], { lh: 46 });
          K.pop(tl, req, C.who - 0.15);
          K.fade(tl, req.rows[1], C.what - 0.1, 0.4, 1, 0.25);
          K.fade(tl, req.rows[2], C.channels - 0.1, 0.4, 1, 0.25);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
