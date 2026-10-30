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
          // HTTP/3 runs on QUIC over UDP: three lanes in one connection; B loses a packet and only B waits.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), pk = el("g", {}, svg), fx = el("g", {}, svg);
          HV.browser(top);
          HV.server(top);
          HV.pipe(lines, 172);
          var LY = [HV.Y - 54, HV.Y, HV.Y + 54];
          LY.forEach(function (y) { HV.lane(lines, y); });
          var q = HV.tag(svg, 1172, "QUIC · UDP");
          HV.pop(tl, q, Math.max(0.05, C.quic - 0.1));
          HV.pulse(tl, q, C.udp - 0.05, 1.1);
          // each lane is its own stream; lane B loses the packet at x = 610 on "each" and holds until "loss",
          // while A and C keep flowing; then the gap is filled and B carries on (x = 610 keeps the two held
          // B packets clear of the entry fade)
          var t1 = C.each - 0.05, t2 = C.loss + 0.1, xl = 610, gap = 0.55, P = [];
          [0, 1, 2].forEach(function (j) {
            var eL = t1 - (xl - HV.XA) / HV.V + (j - 1) * gap / 3;
            for (var k = Math.ceil((-HV.D - eL) / gap); eL + k * gap < C.dur; k++) {
              var p = { n: HV.spkt(pk, "ABC"[j]), e: eL + k * gap, y: LY[j] };
              if (j === 1 && k === 0) { p.pause = [t1, t2]; p.gone = [t1, t2]; }
              else if (j === 1 && k > 0 && p.e < t1) { p.pause = [t1, t2]; p.wait = true; }
              else if (j === 1 && k > 0) { p.e += t2 - t1; }
              P.push(p);
            }
          });
          HV.flow(tl, C.dur, P);
          var x = HV.cross(fx, xl, LY[1]);
          HV.popX(tl, x, t1 + 0.05);
          tl.fromTo(x, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, t2);
          HV.pop(tl, HV.say(svg, "EACH STREAM ON ITS OWN"), C.stream - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
