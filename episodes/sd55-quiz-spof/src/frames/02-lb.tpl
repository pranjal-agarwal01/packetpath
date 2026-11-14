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
          // One: two app servers behind one load balancer. The load balancer: if it dies, nothing gets in.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg);
          K.seg(lines, [250, 1200], [390, 1200], "ln");
          K.seg(lines, [690, 1200], [780, 1110], "ln");
          K.seg(lines, [690, 1200], [780, 1300], "ln");
          K.cloud(svg, 180, 1200, null, 0.6);
          var lb = SP.box(svg, 540, 1200, 300, "LOAD BALANCER");
          var sv = el("g", {}, svg);
          K.server(sv, 860, 1080, 60, null);
          K.server(sv, 860, 1270, 60, null);
          SP.answer(tl, svg, 685, 1152, 0, C.lb2);
          K.fade(tl, sv, C.dies - 0.05, 1, 0.3, 0.4);
          K.pop(tl, G.pill(svg, 540, 1440, "NOTHING GETS IN", { align: "mid", size: 30, h: 54 }), C.nothing - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
