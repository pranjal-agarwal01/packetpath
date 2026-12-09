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
          // It emails you a link that carries that token.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var mail = el("g", {}, svg);
          K.envelope(mail, 540, 1060, 180, true);
          K.pop(tl, mail, C.emails - 0.15);
          var link = el("g", {}, svg);
          el("rect", { x: 110, y: 1196, width: 860, height: 92, rx: 14, class: "card-fg" }, link);
          K.txt(link, 140, 1253, "site.com/reset?token=9fK2xQv7…", "k-code");
          K.pop(tl, link, C.link - 0.15);
          var u = el("path", { d: "M541 1268H937", class: "k-strike" }, svg);
          G.draw(tl, u, K.at(C.carries - 0.05), 0.35);
          K.reveal(tl, K.txt(svg, 740, 1340, "THE TOKEN", "lab-fg mid"), C.token - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
