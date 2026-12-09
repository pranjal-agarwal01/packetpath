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
          // Hook (and the cover): you join a video call; often your video goes straight to theirs, no server between.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var p = VC.pair(svg, 1220);
          var line = K.seg(svg, [330, 1220], [750, 1220], "ln-fg");
          var srv = el("g", {}, svg);
          K.server(srv, 540, 1010, 70, null);
          K.cross(srv, 600, 1030, 20);
          var pp = G.pill(svg, 540, 1430, "STRAIGHT TO THEM", { align: "mid", size: 30, h: 54 });
          K.punch(tl, p.a, C.join - 0.05, 1.05);
          K.punch(tl, pp, C.straight - 0.05, 1.06);
          K.punch(tl, srv, C.server - 0.05, 1.08);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
