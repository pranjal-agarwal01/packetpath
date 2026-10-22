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
          // Hook (and the cover): the phone already says the order is placed; the work hasn't happened.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg);
          QU.phone(top, 270, 1240, 170, 270, ["ORDER", "PLACED"]);
          var ok = QU.check(top, 270, 1180, 24);
          var w = QU.worker(top, 760, 1250, "idle");
          var yet = G.pill(svg, 760, 1140, "WORK: NOT DONE YET", { align: "mid", size: 26, outline: true });
          QU.pulse(tl, ok, C.replies, 1.25);
          QU.pop(tl, yet, C.done - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
