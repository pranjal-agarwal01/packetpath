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
          // The problem: both sides need that same key, and anyone who sees it in transit can read everything.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var p1 = K.person(svg, 170, 1130, 0.75), p2 = K.person(svg, 910, 1130, 0.75);
          var ln = K.arrow(svg, [250, 1130], [830, 1130], "ln");
          var k = K.key(svg, 0, 0, 1.1);
          k.setAttribute("opacity", "0");
          K.travel(tl, k, [300, 1110], [780, 1110], C.same - 0.1, 1.2);
          var spy = el("g", {}, svg);
          K.person(spy, 540, 1350, 0.7, true);
          K.txt(spy, 540, 1460, "ANYONE WATCHING", "lab mid sm");
          K.pop(tl, spy, C.anyone - 0.2);
          K.pop(tl, G.pill(svg, 540, 1240, "READS EVERYTHING", { align: "mid", size: 26, h: 46 }), C.everything - 0.15);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
