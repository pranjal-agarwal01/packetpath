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
          // Hook (and the cover): your email never goes straight to your friend; it crosses at least two servers.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg);
          K.seg(lines, [300, 1170], [420, 1080], "ln");
          K.seg(lines, [480, 1060], [600, 1060], "ln");
          K.seg(lines, [660, 1080], [780, 1170], "ln");
          var s1 = K.server(top, 450, 1040, 70, null), s2 = K.server(top, 630, 1040, 70, null);
          K.txt(top, 540, 1150, "2 SERVERS", "lab-fg mid");
          K.laptop(top, 220, 1260, "YOU", 0.8);
          K.phone(top, 870, 1250, "FRIEND", 0.8);
          K.seg(lines, [330, 1300], [800, 1300], "dash");
          var x = K.cross(svg, 565, 1300, 22);
          var pill = G.pill(svg, 540, 1450, "NEVER STRAIGHT THERE", { align: "mid", size: 30, h: 54 });
          K.punch(tl, x, C.never - 0.05, 1.2);
          K.punch(tl, s1, C.two - 0.05, 1.08);
          K.punch(tl, s2, C.two + 0.05, 1.08);
          K.punch(tl, pill, C.servers - 0.05, 1.05);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
