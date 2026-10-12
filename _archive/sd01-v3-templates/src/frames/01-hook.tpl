<!DOCTYPE html>
<html>
  <head><meta charset="UTF-8"></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .pt { fill: #f2f2f0; }
        .caret { fill: #f2f2f0; }
        .key-base { fill: none; stroke: #4a4a48; stroke-width: 2.4; }
        .key-top { fill: #0b0b0b; stroke: #f2f2f0; stroke-width: 2.6; }
        .key-t { font: 500 36px "Geist Mono", monospace; fill: #f2f2f0; letter-spacing: 0.04em; text-anchor: middle; }
        .ripple { fill: none; stroke: #f2f2f0; stroke-width: 2; }
      </style>
      <div id="root" data-composition-id="__ID__" data-width="1080" data-height="1920">
        <div id="__ID__-pw" class="pw"><svg id="__ID__-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg" /></div>
      </div>
      <script>
        /*__LIB__*/
        /*__CUES__*/
        (function () {
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var wrap = document.getElementById("__ID__-pw");
          var tl = gsap.timeline({ paused: true });

          document.fonts.load('600 150px "Geist"').then(function () {
            // sample the word into dot targets
            var cv = document.createElement("canvas");
            cv.width = 1080; cv.height = 360;
            var cx = cv.getContext("2d");
            cx.fillStyle = "#fff";
            cx.font = '600 150px "Geist"';
            cx.textAlign = "center";
            cx.fillText("google.com", 540, 230);
            var right = 540 + cx.measureText("google.com").width / 2;
            var px = cx.getImageData(0, 0, 1080, 360).data, pts = [];
            for (var y = 0; y < 360; y += 7) for (var x = (y / 7) % 2 ? 3 : 0; x < 1080; x += 7) {
              if (px[(y * 1080 + x) * 4 + 3] > 140) pts.push([x, y + 930]);
            }
            var keep = Math.max(1, Math.ceil(pts.length / 640));
            pts = pts.filter(function (_, i) { return i % keep === 0; });

            var layer = el("g", {}, svg), dots = [];
            pts.forEach(function (p, i) {
              var ang = G.rnd(i + 11) * Math.PI * 2, rad = Math.sqrt(G.rnd(i + 23));
              dots.push({
                n: el("circle", { r: 3.6, class: "pt", cx: 0, cy: 0 }, layer),
                sx: 540 + Math.cos(ang) * rad * 430, sy: 1150 + Math.sin(ang) * rad * 240,
                tx: p[0], ty: p[1], d: G.rnd(i + 37) * 0.35, f: G.rnd(i + 53) * 0.5, ph: G.rnd(i + 71) * 6.28,
              });
            });
            var S = { a: 0, m: 0, w: 0 };
            function ease(t) { return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; }
            function paint() {
              for (var i = 0; i < dots.length; i++) {
                var o = dots[i];
                var m = ease(Math.min(1, Math.max(0, S.m * 1.35 - o.d)));
                var wx = Math.sin(S.w + o.ph) * 14 * (1 - m), wy = Math.cos(S.w * 0.8 + o.ph) * 10 * (1 - m);
                o.n.setAttribute("cx", (o.sx + (o.tx - o.sx) * m + wx).toFixed(1));
                o.n.setAttribute("cy", (o.sy + (o.ty - o.sy) * m + wy).toFixed(1));
                o.n.setAttribute("opacity", Math.min(1, Math.max(0, S.a * 1.5 - o.f)).toFixed(2));
              }
            }
            paint();
            tl.fromTo(S, { w: 0 }, { w: 7, duration: C.dur, ease: "none", onUpdate: paint }, 0);
            tl.fromTo(S, { a: 0 }, { a: 1, duration: 0.9, ease: "power1.out", onUpdate: paint, immediateRender: false }, 0.2);
            tl.fromTo(S, { m: 0 }, { m: 1, duration: Math.max(1.0, C.google_e - C.type + 0.4), ease: "none", onUpdate: paint, immediateRender: false }, C.type - 0.15);

            // caret after the word, blinking until enter
            var caret = el("rect", { x: right + 14, y: 1066, width: 7, height: 124, class: "caret", opacity: 0 }, svg);
            var B = { t: 0 };
            function blink() { caret.setAttribute("opacity", (B.t % 0.9) < 0.5 ? 1 : 0); }
            var bd = Math.max(0.1, C.enter - C.google_e - 0.1);
            tl.fromTo(B, { t: 0 }, { t: bd, duration: bd, ease: "none", onUpdate: blink, immediateRender: false }, C.google_e + 0.1);
            tl.fromTo(caret, { attr: { opacity: 1 } }, { attr: { opacity: 0 }, duration: 0.1, immediateRender: false }, C.enter);

            // the enter key
            var key = el("g", { opacity: 0 }, svg);
            el("rect", { x: 400, y: 1316, width: 280, height: 106, rx: 18, class: "key-base" }, key);
            var top = el("g", {}, key);
            el("rect", { x: 400, y: 1302, width: 280, height: 104, rx: 18, class: "key-top" }, top);
            el("text", { x: 540, y: 1366, class: "key-t" }, top).textContent = "enter ⏎";
            var rip = el("circle", { cx: 540, cy: 1356, r: 10, class: "ripple", opacity: 0 }, svg);
            tl.fromTo(key, { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, C.enter - 0.55);
            tl.fromTo(top, { y: 0 }, { y: 12, duration: 0.08, ease: "power2.in" }, C.enter);
            tl.fromTo(top, { y: 12 }, { y: 0, duration: 0.3, ease: "back.out(2)", immediateRender: false }, C.enter + 0.08);
            tl.fromTo(rip, { attr: { r: 40 }, opacity: 0.7 }, { attr: { r: 260 }, opacity: 0, duration: 0.7, ease: "power2.out", immediateRender: false }, C.enter + 0.04);
            tl.fromTo(layer, { scale: 1, svgOrigin: "540 1150" }, { scale: 1.03, duration: 0.12, ease: "power2.out", immediateRender: false }, C.enter + 0.04);
            tl.fromTo(layer, { scale: 1.03, svgOrigin: "540 1150" }, { scale: 1, duration: 0.4, ease: "power2.out", immediateRender: false }, C.enter + 0.16);

            // "the page is just... there": it loaded
            var loaded = G.pill(svg, 540, 1478, "PAGE LOADED · 0.45 s", { align: "mid" });
            tl.fromTo(loaded, { opacity: 0, scale: 0.6, transformOrigin: "50% 50%" },
              { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.there - 0.05);
            tl.fromTo(loaded, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, C.seven - 0.25);

            // "can you name them?": seven blanks waiting to be filled in
            var qs = el("g", {}, svg);
            for (var q = 0; q < 7; q++) {
              var gq = el("g", { transform: "translate(" + (189 + q * 117) + " 1478)" }, qs);
              var inner = el("g", {}, gq);
              el("rect", { x: -40, y: -40, width: 80, height: 80, rx: 14, class: "pill-o" }, inner);
              var tq = el("text", { x: 0, y: 15, class: "pill-ot mid" }, inner);
              tq.setAttribute("style", "font-size:44px");
              tq.textContent = "?";
              tl.fromTo(inner, { opacity: 0, scale: 0.3, y: 30, transformOrigin: "50% 50%" },
                { opacity: 1, scale: 1, y: 0, duration: 0.38, ease: "back.out(2.2)" }, C.seven + q * 0.07);
            }
            tl.fromTo(qs, { scale: 1, svgOrigin: "540 1478" }, { scale: 1.08, duration: 0.15, ease: "power2.out", immediateRender: false }, C.name);
            tl.fromTo(qs, { scale: 1.08, svgOrigin: "540 1478" }, { scale: 1, duration: 0.45, ease: "power2.out", immediateRender: false }, C.name + 0.15);

            G.punches(tl, svg, [C.google_e, C.enter, C.seven]);
            G.seam(tl, wrap, C);
            window.__timelines["__ID__"] = tl;
          });
        })();
      </script>
    </template>
  </body>
</html>
