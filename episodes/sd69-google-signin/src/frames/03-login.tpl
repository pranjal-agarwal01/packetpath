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
          // You log in on Google's page, so the app never sees your password.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var pg = el("g", {}, svg);
          K.browser(pg, 540, 1110, 560, 280);
          K.txt(pg, 540, 1030, "GOOGLE SIGN-IN PAGE", "lab-fg mid sm");
          el("rect", { x: 330, y: 1065, width: 420, height: 58, rx: 10, class: "card" }, pg);
          K.txt(pg, 352, 1103, "EMAIL", "lab sm");
          el("rect", { x: 330, y: 1145, width: 420, height: 58, rx: 10, class: "card-fg" }, pg);
          K.txt(pg, 352, 1183, "PASSWORD  ••••••", "lab-fg sm");
          K.pop(tl, pg, C.log - 0.15);
          var lk = K.lock(svg, 790, 1180, 0.7);
          K.popIn(tl, lk, C.page - 0.1);
          K.pop(tl, G.pill(svg, 540, 1400, "THE APP NEVER SEES IT", { align: "mid", size: 28, h: 52, outline: true }), C.never - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
