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
          // QUIC also connects faster, and the connection survives the phone moving from Wi-Fi to mobile data.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), pk = el("g", {}, svg);
          var PX = 210, xs = HV.X1 - 16, xe = PX + 86;
          HV.phone(top, PX, HV.Y);
          HV.server(top);
          el("path", { d: "M" + (PX + 70) + " " + HV.Y + "H" + HV.X1, class: "ln-fg" }, lines);
          // data keeps coming down the same connection the whole time, through the switch
          var gap = 0.5, P = [];
          for (var k = Math.ceil(-((xs - xe) / HV.V) / gap); k * gap < C.dur; k++) P.push({ n: HV.cube(pk), e: k * gap, y: HV.Y });
          HV.flow(tl, C.dur, P, xs, xe);
          var wifi = G.pill(svg, PX, 1166, "WI-FI", { align: "mid", size: 24, h: 40 });
          var mob = G.pill(svg, PX, 1166, "MOBILE", { align: "mid", size: 24, h: 40 });
          [wifi, mob].forEach(function (g) { g.querySelector("text").setAttribute("data-layout-allow-overlap", ""); });
          mob.setAttribute("opacity", 0);
          HV.pulse(tl, wifi, C.wifi - 0.05, 1.12);
          tl.fromTo(wifi, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, C.mobile - 0.1);
          tl.fromTo(mob, { opacity: 0 }, { opacity: 1, duration: 0.2, immediateRender: false }, C.mobile - 0.1);
          HV.pop(tl, HV.say(svg, "FEWER ROUND TRIPS TO CONNECT", 1062, 28), Math.max(0.05, C.faster - 0.1));
          HV.pop(tl, HV.tag(svg, 1374, "SAME CONNECTION", 540), C.survive - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
