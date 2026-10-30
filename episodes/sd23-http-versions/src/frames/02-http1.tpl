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
          // HTTP/1.1: one request at a time per connection, so browsers open several connections at once.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg), req = el("g", {}, svg);
          HV.browser(top);
          HV.server(top);
          var L = [HV.Y - 56, HV.Y, HV.Y + 56];
          HV.line(lines, L[1]);
          var more = el("g", { opacity: 0 }, lines);
          HV.line(more, L[0]);
          HV.line(more, L[2]);
          HV.tag(svg, 1196, "HTTP/1.1");
          HV.pop(tl, HV.say(svg, "ONE REQUEST AT A TIME"), Math.max(0.05, C.one - 0.1));
          tl.fromTo(more, { opacity: 0 }, { opacity: 1, duration: 0.4, ease: "power2.out", immediateRender: false }, C.several - 0.15);
          var d = 0.62, t1 = Math.max(0.05, C.one - 0.15), t2 = t1 + 2 * d + 0.2, t3 = C.connections - 0.15;
          HV.trips(tl, req, C.dur, [[L[1], t1], [L[1], t2], [L[0], t3], [L[1], t3], [L[2], t3]], d);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
