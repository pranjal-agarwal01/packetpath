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
          // Your endpoint checks the signature, so it knows the call is real, and replies 200 quickly.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var s = K.sheet(svg, 180, 1030, 720, [{ t: "HEADER  signature: t=…,v1=…", c: "k-code-d" }], { lh: 50 });
          K.pop(tl, s, C.signature - 0.2);
          var ok = el("g", {}, svg);
          K.check(ok, 330, 1220, 24);
          K.txt(ok, 375, 1230, "SIGNED BY THE PROVIDER", "lab-fg");
          K.pop(tl, ok, C.real - 0.15);
          K.popIn(tl, G.pill(svg, 540, 1380, "200 OK, QUICKLY", { align: "mid", size: 36, h: 62 }), C.replies - 0.1);
          K.reveal(tl, K.txt(svg, 540, 1470, "HEAVY WORK AFTER, NOT BEFORE", "lab mid sm"), C.quickly);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
