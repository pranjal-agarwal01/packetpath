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
          // A long link comes in; the service hands back a short code.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          var lg = US.card(top, 540, 1060, 820, 72, US.LONG, { start: true, size: 28, cls: "card", tcls: "mono" });
          US.seg(lines, [540, 1098], [540, 1180], "ln-dim");
          var sv = US.service(top, 540, 1276, "SHORTENER");
          var code = US.card(top, 540, 1428, 300, 76, US.CODE, { size: 40 });
          US.pop(tl, lg, C.long - 0.25);
          US.travel(tl, req, [540, 1100], [[[540, 1186], 0.4]], C.comes);
          US.pop(tl, sv, C.service - 0.3);
          tl.fromTo(code, { opacity: 0, y: -40 }, { opacity: 1, y: 0, duration: 0.42, ease: "power3.out" }, C.code - 0.2);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
