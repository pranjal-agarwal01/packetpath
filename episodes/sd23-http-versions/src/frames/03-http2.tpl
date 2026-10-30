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
          // HTTP/2: every request over one connection, as separate streams (A, B, C) that take turns.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), pk = el("g", {}, svg);
          HV.browser(top);
          HV.server(top);
          HV.pipe(lines, 64);
          var t0 = Math.max(0.05, C.sends - 0.1), P = [];
          for (var k = 0; k < 18; k++) P.push({ n: HV.spkt(pk, "ABC"[k % 3]), e: t0 + k * 0.32, y: HV.Y });
          HV.flow(tl, C.dur, P);
          HV.pop(tl, HV.tag(svg, 1222, "HTTP/2 · ONE CONNECTION"), C.one - 0.1);
          HV.pop(tl, HV.say(svg, "STREAMS TAKE TURNS"), C.streams - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
