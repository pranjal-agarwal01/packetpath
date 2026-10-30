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
          // Cut off from the data centers, the DNS servers, by design, stop announcing their routes (BGP).
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), routes = el("g", {}, svg), top = el("g", {}, svg);
          // the link back to the data centers is already cut
          MO.seg(lines, [250, 1202], [430, 1212], "cut-l");
          var dcs = MO.dc(top, 200, 1230, 64, "DATA CENTERS", "lab mid sm");
          dcs.setAttribute("opacity", 0.55);
          MO.cross(svg, 340, 1207, 18);
          var dns = MO.dc(top, 480, 1260, 96, "DNS SERVERS");
          MO.fade(tl, dns.hi, C.dns - 0.1, 0, 1);
          // route announcements fanning out to the internet
          MO.cloud(svg, 820, 1230);
          var net = el("text", { x: 820, y: 1314, class: "lab mid sm" }, svg);
          net.textContent = "THE INTERNET";
          // tips sit on an arc 18 px outside the cloud's left bump (centre 757 1229, radius 48)
          var o = [540, 1224], ends = [[700, 1196], [691, 1229], [700, 1262]], arrows = [];
          ends.forEach(function (e) {
            var p = MO.seg(routes, o, e, "ln-fg");
            var h = G.arrowHead(routes, e[0], e[1], Math.atan2(e[1] - o[1], e[0] - o[0]), "ln-fg");
            arrows.push([p, h]);
          });
          var rl = el("text", { x: 640, y: 1162, class: "lab-fg mid sm" }, routes);
          rl.textContent = "ROUTES";
          var dz = G.pill(svg, 540, 1440, "BY DESIGN: STOP ANNOUNCING ROUTES (BGP)", { align: "mid", size: 24, h: 44 });
          MO.pop(tl, dz, C.design - 0.12);
          // "stopped announcing their routes": every route pulls back into the DNS servers
          arrows.forEach(function (a, k) {
            var t = C.stopped - 0.1 + k * 0.12, len = a[0].getTotalLength();
            MO.fade(tl, a[1], t, 1, 0, 0.12);
            tl.fromTo(a[0], { attr: { "stroke-dasharray": len + " " + len, "stroke-dashoffset": 0 } },
              { attr: { "stroke-dashoffset": len }, duration: 0.5, ease: "power2.in", immediateRender: false }, t);
          });
          MO.fade(tl, rl, C.stopped + 0.2, 1, 0, 0.4);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
