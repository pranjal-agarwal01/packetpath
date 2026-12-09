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
          // First, the site gives the same reply whether or not your account exists.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var asks = el("g", {}, svg);
          K.card(asks, 270, 1060, 380, 84, "ACCOUNT EXISTS", { lit: true, size: 24 });
          K.card(asks, 270, 1250, 380, 84, "NO ACCOUNT", { lit: true, size: 24 });
          K.pop(tl, asks, C.site - 0.15);
          var reply = el("g", {}, svg);
          K.arrow(reply, [470, 1070], [640, 1140], "ln");
          K.arrow(reply, [470, 1240], [640, 1170], "ln");
          el("rect", { x: 660, y: 1095, width: 330, height: 120, rx: 14, class: "card-fg" }, reply);
          K.txt(reply, 825, 1145, "CHECK YOUR", "lab-fg mid sm");
          K.txt(reply, 825, 1185, "EMAIL", "lab-fg mid sm");
          K.pop(tl, reply, C.same - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1420, "SAME REPLY EITHER WAY", { align: "mid", size: 30, h: 54 }), C.exists - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
