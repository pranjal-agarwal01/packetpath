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
          // Logged in, but trying to delete someone else's post? You're known, not allowed. That's a 403.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var r = AU.req(svg, 1070, "DELETE /posts/42");
          K.pop(tl, r, C.delete - 0.15);
          K.reveal(tl, K.txt(svg, 540, 1150, "THE POST BELONGS TO SOMEONE ELSE", "lab mid sm"), C.someone - 0.1);
          var kn = el("g", {}, svg);
          K.check(kn, 330, 1250, 22);
          K.txt(kn, 370, 1260, "KNOWN", "lab-fg");
          K.pop(tl, kn, C.known - 0.12);
          var na = el("g", {}, svg);
          K.cross(na, 620, 1250, 22);
          K.txt(na, 660, 1260, "NOT ALLOWED", "lab-fg");
          K.pop(tl, na, C.not - 0.12);
          K.popIn(tl, G.pill(svg, 540, 1400, "403 FORBIDDEN", { align: "mid", size: 40, h: 70 }), C.four - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
