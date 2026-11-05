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
          // Each side mixes the other's share with its own private key. Both get the same secret.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          K.txt(svg, 300, 1050, "BROWSER", "lab mid");
          K.txt(svg, 780, 1050, "SERVER", "lab mid");
          var sh = el("g", {}, svg);
          K.txt(sh, 300, 1120, "share B", "k-code mid");
          K.txt(sh, 780, 1120, "share A", "k-code mid");
          K.pop(tl, sh, C.share - 0.15);
          var pr = el("g", {}, svg);
          K.txt(pr, 300, 1190, "+ private a", "k-code mid");
          K.txt(pr, 780, 1190, "+ private b", "k-code mid");
          K.pop(tl, pr, C.private - 0.15);
          var sec = el("g", {}, svg);
          K.key(sec, 300, 1300, 1.2);
          K.key(sec, 780, 1300, 1.2);
          K.txt(sec, 300, 1370, "SECRET", "lab-fg mid");
          K.txt(sec, 780, 1370, "SECRET", "lab-fg mid");
          K.txt(sec, 540, 1318, "=", "k-num");
          K.pop(tl, sec, C.same - 0.15);
          K.pop(tl, G.pill(svg, 540, 1450, "NOBODY WATCHING CAN WORK IT OUT", { align: "mid", size: 24, h: 44, outline: true }), C.secret + 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
