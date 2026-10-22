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
          // Consistent hashing puts the servers on a ring, and every key on the same ring.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var top = el("g", {}, svg);
          var r = CH.ring(top);
          var KEYS = [50, 80, 130, 160, 190, 235, 250, 320, 345], SRV = [[30, "S0"], [110, "S1"], [220, "S2"], [300, "S3"]];
          var ns = SRV.map(function (s) { return CH.node(top, s[0], s[1]); });
          var ks = KEYS.map(function (a) { return CH.rdot(top, a); });
          ns.forEach(function (n, i) { tl.fromTo(n, { opacity: 0, scale: 0.6, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.servers - 0.1 + i * 0.12); });
          ks.forEach(function (k, i) { tl.fromTo(k, { opacity: 0 }, { opacity: 1, duration: 0.25 }, C.key - 0.1 + i * 0.07); });
          var one = G.pill(svg, 540, 1478, "SERVERS + KEYS, ONE RING", { align: "mid", size: 28 });
          CH.pop(tl, one, C.same - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
