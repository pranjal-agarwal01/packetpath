<!DOCTYPE html>
<html>
  <head><meta charset="UTF-8"></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        #root { position: absolute; inset: 0; font-family: "Geist", sans-serif; }
        #cap-layer { position: absolute; inset: 0; }
        .cap-group { position: absolute; left: 60px; right: 60px; top: 244px; text-align: center;
          font: 500 54px/1.2 "Geist", sans-serif; letter-spacing: -0.012em; color: #8c8c8a; }
        .cap-w { display: inline-block; position: relative; margin: 0 0.12em; will-change: transform, opacity, filter; }
        .cap-w.k { color: #f2f2f0; font-weight: 600; }
        .cap-u { position: absolute; left: 0; right: 0; bottom: -2px; height: 4px; background: #f2f2f0; border-radius: 2px; }
      </style>

      <div id="root" data-composition-id="captions" data-width="1080" data-height="1920"><div id="cap-layer"></div></div>

      <script>
        /*__CUES__*/
        (function () {
          var root = document.getElementById("cap-layer");
          var tl = gsap.timeline({ paused: true });
          var groups = CAPS.groups, gate = 0;
          groups.forEach(function (grp, gi) {
            var box = document.createElement("div");
            box.className = "cap-group";
            box.id = "cap-" + gi;
            root.appendChild(box);
            grp.forEach(function (w, wi) {
              var span = document.createElement("span");
              span.className = "cap-w" + (w.k ? " k" : "");
              span.textContent = w.w;
              box.appendChild(span);
              if (wi < grp.length - 1) box.appendChild(document.createTextNode(" "));
              var t = Math.max(0, w.s - 0.05, gate);
              // key words land with a small pop so the important term hits on the beat
              tl.fromTo(span, { opacity: 0, y: 10, filter: "blur(6px)", scale: w.k ? 1.3 : 1 },
                { opacity: 1, y: 0, filter: "blur(0px)", scale: 1, duration: w.k ? 0.36 : 0.26,
                  ease: w.k ? "back.out(2.4)" : "power2.out" }, t);
              if (w.k) {
                var u = document.createElement("span");
                u.className = "cap-u";
                span.appendChild(u);
                tl.fromTo(u, { scaleX: 0, transformOrigin: "0% 50%" },
                  { scaleX: 1, duration: 0.32, ease: "power3.out" }, t + 0.08);
              }
            });
            var next = groups[gi + 1];
            if (next) {
              var out = Math.max(grp[grp.length - 1].e + 0.02, next[0].s - 0.26);
              tl.fromTo(box, { opacity: 1, filter: "blur(0px)" },
                { opacity: 0, filter: "blur(8px)", duration: 0.16, ease: "power2.in", immediateRender: false }, out);
              gate = out + 0.17;
            }
          });
          window.__timelines["captions"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
