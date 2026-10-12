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
          // One picture: a crowd of users, one server, requests pouring in until it gives out.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var A = [372, 1182], B = [770, 1248];
          var lnk = LBS.seg(svg, A, B, "ln");
          var crowd = LBS.users(svg, 300, 1182, 5, 3);
          var at = [-60, 0, -60], size = [120, 120, 120];
          var srv = LBS.box(svg, 770, 1300, at, size);
          var dead = LBS.box(svg, 770, 1300, at, size, "dead");
          var lab = el("text", { x: 770, y: 1408, class: "lab-fg mid" }, svg);
          lab.textContent = "1 SERVER";
          var req = el("g", {}, svg);

          crowd.dots.forEach(function (d, i) {
            tl.fromTo(d, { opacity: 0 }, { opacity: 1, duration: 0.25, ease: "power2.out" }, C.million - 0.15 + i * 0.03);
          });
          tl.fromTo(crowd.g.lastChild, { opacity: 0 }, { opacity: 1, duration: 0.3 }, C.users);
          tl.fromTo(srv, { opacity: 0 }, { opacity: 1, duration: 0.4, ease: "power2.out" }, 0.1);
          tl.fromTo(lab, { opacity: 0 }, { opacity: 0.55, duration: 0.4 }, 0.1);
          tl.set(dead, { opacity: 0 }, 0);
          G.draw(tl, lnk, C.users_e - 0.15, 0.35);
          // "only one server": the label brightens
          tl.fromTo(lab, { opacity: 0.55 }, { opacity: 1, duration: 0.25, immediateRender: false }, C.one - 0.05);

          // requests stream in from the crowd, one every 0.3s, until "won't last"
          for (var t = C.users_e + 0.15, i = 0; t < C.last - 0.45; t += 0.3, i++) {
            var p = LBS.packet(req);
            tl.fromTo(p, { x: A[0], y: A[1], opacity: 0 }, { opacity: 1, duration: 0.08, immediateRender: false }, t);
            tl.fromTo(p, { x: A[0], y: A[1] }, { x: B[0] - 70, y: B[1] - 12, duration: 0.75, ease: "none", immediateRender: false }, t);
            tl.fromTo(p, { opacity: 1 }, { opacity: 0, duration: 0.12, immediateRender: false }, t + 0.66);
          }

          // it gives out
          tl.fromTo(srv, { opacity: 1 }, { opacity: 0, duration: 0.3, immediateRender: false }, C.last - 0.1);
          tl.fromTo(dead, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.last - 0.1);
          tl.fromTo(lab, { opacity: 1 }, { opacity: 0.5, duration: 0.3, immediateRender: false }, C.last - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
