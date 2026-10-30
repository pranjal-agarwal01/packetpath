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
          // That connection is TCP: one packet (B) goes missing and every stream behind it waits for the resend.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), pk = el("g", {}, svg), fx = el("g", {}, svg);
          HV.browser(top);
          HV.server(top);
          HV.pipe(lines, 64);
          HV.pop(tl, HV.tag(svg, 1222, "TCP"), Math.max(0.05, C.tcp - 0.1));
          // the pipe is already flowing at the start; the packet at x = 590 when "missing" is said is lost (a B),
          // and the C, A and B behind it stop and turn hollow: TCP hands nothing on until the gap is filled
          var ts = C.missing - 0.05, xl = 590, gap = 0.32, eL = ts - (xl - HV.XA) / HV.V, P = [];
          for (var k = Math.ceil((-HV.D - eL) / gap); k <= 3; k++) {
            var p = { n: HV.spkt(pk, "ABC"[((k + 1) % 3 + 3) % 3]), e: eL + k * gap, y: HV.Y };
            if (k === 0) { p.pause = [ts, Infinity]; p.gone = [ts, Infinity]; }
            if (k > 0) { p.pause = [ts, Infinity]; p.wait = true; }
            P.push(p);
          }
          HV.flow(tl, C.dur, P);
          HV.popX(tl, HV.cross(fx, xl, HV.Y), ts + 0.05);
          HV.pop(tl, HV.say(svg, "EVERY STREAM WAITS"), C.waits - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
