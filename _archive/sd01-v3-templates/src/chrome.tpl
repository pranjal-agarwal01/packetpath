<!DOCTYPE html>
<html>
  <head><meta charset="UTF-8"></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        #root { position: absolute; inset: 0; color: #f2f2f0; font-family: "Geist", sans-serif; }
        #chrome-svg { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: visible; }
        .brand { font: 600 32px "Geist", sans-serif; letter-spacing: 0.22em; fill: #f2f2f0; }
        .ep { font: 500 28px "Geist Mono", monospace; letter-spacing: 0.14em; fill: #8c8c8a; }
        .rail-base { stroke: #2a2a28; stroke-width: 2; fill: none; }
        .tick { stroke: #4a4a48; stroke-width: 2; }
        .fill { stroke: #f2f2f0; stroke-width: 4; stroke-linecap: round; fill: none; }
        .hatch { stroke: #333331; stroke-width: 1.6; fill: none; }
        .rail { stroke: #5a5a58; stroke-width: 2; fill: none; }
        .rail-on { stroke: #f2f2f0; stroke-width: 4.5; fill: none; stroke-linecap: round; }
        .edge { stroke: #9a9a98; stroke-width: 2.4; fill: none; stroke-linejoin: round; stroke-linecap: round; }
        .edge-back { stroke: #3c3c3a; stroke-width: 1.8; fill: none; }
        .hi .edge { stroke: #f2f2f0; stroke-width: 3; }
        .hi .edge-back { stroke: #6a6a68; }
        .solid { stroke: none; }
        .solid-y { fill: #f2f2f0; }
        .solid-x { fill: #b9b9b7; }
        .solid-z { fill: #d8d8d6; }
        .solid-edge { stroke: #050505; stroke-width: 1.2; fill: none; }
        .lbl { font: 500 28px "Geist Mono", monospace; letter-spacing: 0.06em; text-anchor: middle; }
        .lbl-dim { fill: #6e6e6c; }
        .lbl-on { fill: #f2f2f0; font-weight: 600; }
        .dot { fill: #4a4a48; }
        .chk-c { fill: #f2f2f0; }
        .chk-m { stroke: #050505; stroke-width: 3.6; fill: none; stroke-linecap: round; stroke-linejoin: round; }
        .brk { stroke: #8c8c8a; stroke-width: 2.4; fill: none; }
        .pill { fill: #f2f2f0; }
        .pill-t { font: 500 26px "Geist Mono", monospace; letter-spacing: 0.1em; fill: #050505; text-anchor: middle; }
        .corner { stroke: #8c8c8a; stroke-width: 3; fill: none; }
        .tag-t { font: 500 28px "Geist Mono", monospace; letter-spacing: 0.1em; fill: #050505; }
        .readout { font: 400 28px "Geist Mono", monospace; letter-spacing: 0.04em; fill: #8c8c8a; text-anchor: end; }
        .drop { stroke: #8c8c8a; stroke-width: 2.4; stroke-dasharray: 2 9; stroke-linecap: round; fill: none; }
        .drop-dot { fill: #f2f2f0; }
      </style>

      <div id="root" data-composition-id="chrome" data-width="1080" data-height="1920">
        <svg id="chrome-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg" />
      </div>

      <script>
        /*__LIB__*/
        /*__CUES__*/
        (function () {
          var svg = document.getElementById("chrome-svg");
          var el = G.el;
          var tl = gsap.timeline({ paused: true });
          var T = CUES.total, F = CUES.frames;

          // ---- header + progress -------------------------------------------------------
          var head = el("g", { id: "ch-head" }, svg);
          el("text", { x: 80, y: 148, class: "brand" }, head).textContent = "PACKET PATH";
          var ep = el("text", { x: 1000, y: 147, class: "ep", "text-anchor": "end" }, head);
          ep.textContent = "SYSTEM DESIGN · 01";
          el("path", { d: "M80 190H1000", class: "rail-base" }, head);
          F.forEach(function (t) {
            var x = 80 + 920 * (t / T);
            el("path", { d: "M" + x.toFixed(1) + " 184V196", class: "tick" }, head);
          });
          var fill = el("path", { id: "ch-fill", d: "M80 190H80.5", class: "fill" }, head);
          tl.fromTo(head, { opacity: 0 }, { opacity: 1, duration: 0.4, ease: "power2.out" }, 0);
          var px = 80.5;
          for (var i = 1; i <= F.length; i++) {
            var at = i < F.length ? F[i] : CUES.follow;
            var nx = i < F.length ? 80 + 920 * (F[i] / T) : 1000;
            tl.fromTo(fill, { attr: { d: "M80 190H" + px.toFixed(1) } },
              { attr: { d: "M80 190H" + nx.toFixed(1) }, duration: i < F.length ? 0.5 : 0.8, ease: "power2.inOut", immediateRender: false }, at);
            px = nx;
          }

          // ---- stage strip -------------------------------------------------------------
          var S = 96, SP = 212, N = 7;
          var P = G.persp({ yaw: 0.13, pitch: 0.38, dist: 2300, f: 1420, cx: 540, cy: 700 });
          function sx(k) { return (k - 3) * SP; }
          var strip = el("g", { id: "ch-strip" }, svg);
          var conv = el("g", {}, strip);
          var ZF = S / 2 + 30, ZB = -S / 2 - 30, X0 = sx(0) - 125, X1 = sx(6) + 125;
          function line3(a, b) { var p = P(a), q = P(b); return "M" + p[0].toFixed(1) + " " + p[1].toFixed(1) + "L" + q[0].toFixed(1) + " " + q[1].toFixed(1); }
          var hatch = el("path", { class: "hatch" }, conv);
          var railB = el("path", { class: "rail", d: line3([X0, 0, ZB], [X1, 0, ZB]) }, conv);
          var railF = el("path", { class: "rail", d: line3([X0, 0, ZF], [X1, 0, ZF]) }, conv);
          var railOn = el("path", { class: "rail-on" }, conv);
          function drawHatch(o) {
            var d = "", step = 26, off = (o % 1) * step;
            for (var x = X0 + off; x < X1 - 14; x += step) d += line3([x + 14, 0, ZB + 4], [x, 0, ZF - 4]);
            hatch.setAttribute("d", d);
          }

          var cubes = [], his = [], labels = [], dots = [], checks = [];
          for (var k = 0; k < N; k++) {
            var B = G.box(P, [sx(k) - S / 2, 0, -S / 2], [S, S, S]);
            var g = el("g", { class: "cube" }, strip);
            G.wire(g, B);
            var h = el("g", { class: "hi", opacity: 0 }, strip);
            G.wire(h, B);
            cubes.push(g); his.push(h);
            var lp = P([sx(k), 0, ZF + 40]);
            var lab = el("g", {}, strip);
            var t0 = el("text", { x: lp[0].toFixed(1), y: (lp[1] + 34).toFixed(1), class: "lbl lbl-dim", "data-layout-allow-overlap": "" }, lab);
            t0.textContent = CUES.stages[k];
            var t1 = el("text", { x: lp[0].toFixed(1), y: (lp[1] + 34).toFixed(1), class: "lbl lbl-on", opacity: 0, "data-layout-allow-overlap": "" }, lab);
            t1.textContent = CUES.stages[k];
            labels.push({ g: lab, dim: t0, on: t1 });
            var cp = P([sx(k), S + 46, 0]);
            dots.push(el("circle", { cx: cp[0].toFixed(1), cy: cp[1].toFixed(1), r: 5, class: "dot" }, strip));
            var c = el("g", { transform: "translate(" + cp[0].toFixed(1) + " " + cp[1].toFixed(1) + ")" }, strip);
            var ci = el("g", { opacity: 0 }, c);
            el("circle", { r: 16, class: "chk-c" }, ci);
            el("path", { d: "M-7 0.5L-2 5.5L7.5 -5", class: "chk-m" }, ci);
            checks.push(ci);
          }

          function bracket(a, b, label, y) {
            var g = el("g", { opacity: 0 }, strip);
            var L = P([sx(a) - S / 2 - 10, y, 0]), R = P([sx(b) + S / 2 + 10, y, 0]);
            var Ld = P([sx(a) - S / 2 - 10, y - 22, 0]), Rd = P([sx(b) + S / 2 + 10, y - 22, 0]);
            var path = el("path", { class: "brk", d: "M" + Ld[0] + " " + Ld[1] + "L" + L[0] + " " + L[1] + "L" + R[0] + " " + R[1] + "L" + Rd[0] + " " + Rd[1] }, g);
            var mx = (L[0] + R[0]) / 2, my = (L[1] + R[1]) / 2;
            var w = label.length * 26 * 0.7 + 34;
            var pill = el("g", { transform: "translate(" + mx.toFixed(1) + " " + my.toFixed(1) + ")" }, g);
            var pin = el("g", {}, pill);
            el("rect", { x: -w / 2, y: -22, width: w, height: 44, rx: 7, class: "pill" }, pin);
            el("text", { x: 0, y: 9, class: "pill-t" }, pin).textContent = label;
            return { g: g, path: path, pin: pin };
          }
          var br1 = bracket(0, 3, "FIND & CONNECT", S + 150);
          var br2 = bracket(4, 6, "GET THE PAGE", S + 150);

          // packet + progress rail + drop line, all driven by one stage-position proxy
          var pk = el("g", { id: "ch-packet", opacity: 0 }, strip);
          var drop = el("path", { class: "drop", opacity: 0 }, svg);
          var dropDot = el("circle", { r: 5, class: "drop-dot", opacity: 0 }, svg);
          var st = { p: -0.75, o: 0, bob: 0 };
          function redraw() {
            var x = sx(0) + st.p * SP, s = 40, lift = 12 + 6 * Math.sin(st.bob);
            var B = G.box(P, [x - s / 2, lift, -s / 2], [s, s, s]);
            while (pk.firstChild) pk.removeChild(pk.firstChild);
            G.solid(pk, B);
            var a = P([X0 + 20, 0, ZF]), b = P([Math.max(X0 + 20, x), 0, ZF]);
            railOn.setAttribute("d", "M" + a[0].toFixed(1) + " " + a[1].toFixed(1) + "L" + b[0].toFixed(1) + " " + b[1].toFixed(1));
            var lp = P([x, 0, ZF + 40]);
            drop.setAttribute("d", "M" + lp[0].toFixed(1) + " " + (lp[1] + 52).toFixed(1) + "V893");
            dropDot.setAttribute("cx", lp[0].toFixed(1));
            dropDot.setAttribute("cy", "893");
            drawHatch(st.o);
          }
          redraw();

          // hook: strip draws in
          tl.fromTo([railB, railF], { opacity: 0 }, { opacity: 1, duration: 0.5, ease: "power2.out" }, 0.1);
          tl.fromTo(hatch, { opacity: 0 }, { opacity: 1, duration: 0.8, ease: "power1.out" }, 0.3);
          cubes.forEach(function (c, k) {
            tl.fromTo(c, { opacity: 0, y: -24 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, 0.25 + k * 0.08);
            tl.fromTo(labels[k].g, { opacity: 0 }, { opacity: 1, duration: 0.4, ease: "power2.out" }, 0.55 + k * 0.08);
            tl.fromTo(dots[k], { opacity: 0 }, { opacity: 1, duration: 0.3 }, 0.7 + k * 0.08);
          });
          tl.fromTo([pk, railOn], { opacity: 0 }, { opacity: 1, duration: 0.4 }, 1.1);

          // ambient: conveyor drift + packet bob for the whole film (pure functions of time)
          tl.fromTo(st, { o: 0, bob: 0 }, { o: T * 0.9, bob: T * 3.2, duration: T, ease: "none", onUpdate: redraw }, 0);

          // thesis: labels brighten in order, brackets draw on
          var sv = CUES.seven;
          labels.forEach(function (L, k) {
            tl.fromTo([L.on, his[k]], { opacity: 0 }, { opacity: 1, duration: 0.18, ease: "power2.out" }, sv + k * 0.07);
            tl.fromTo([L.on, his[k]], { opacity: 1 }, { opacity: 0, duration: 0.35, ease: "power2.in", immediateRender: false }, sv + 0.9 + k * 0.03);
          });
          [br1, br2].forEach(function (b, j) {
            var len = b.path.getTotalLength();
            tl.fromTo(b.g, { opacity: 0 }, { opacity: 1, duration: 0.2 }, sv + 0.35 + j * 0.25);
            tl.fromTo(b.path, { attr: { "stroke-dasharray": len, "stroke-dashoffset": len } },
              { attr: { "stroke-dashoffset": 0 }, duration: 0.6, ease: "power2.inOut" }, sv + 0.35 + j * 0.25);
            tl.fromTo(b.pin, { scale: 0.6, opacity: 0, transformOrigin: "50% 50%" },
              { scale: 1, opacity: 1, duration: 0.4, ease: "back.out(1.6)" }, sv + 0.6 + j * 0.25);
          });

          // stage by stage: packet travels, the stage lights, the previous one gets its check
          var ON = CUES.stageOn, CK = CUES.check, RC = CUES.recap;
          ON.forEach(function (t, k) {
            tl.fromTo(st, { p: k === 0 ? -0.75 : k - 1 }, { p: k, duration: 0.55, ease: "power2.inOut", onUpdate: redraw, immediateRender: false }, t);
            tl.fromTo([his[k], labels[k].on], { opacity: 0 }, { opacity: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.2);
            tl.fromTo(labels[k].dim, { opacity: 1 }, { opacity: 0, duration: 0.3, immediateRender: false }, t + 0.2);
          });
          CK.forEach(function (t, k) {
            tl.fromTo(his[k], { opacity: 1 }, { opacity: 0, duration: 0.3, immediateRender: false }, t + 0.05);
            tl.fromTo(labels[k].on, { opacity: 1 }, { opacity: 0.72, duration: 0.3, immediateRender: false }, t + 0.05);
            tl.fromTo(dots[k], { opacity: 1 }, { opacity: 0, duration: 0.15, immediateRender: false }, t);
            tl.fromTo(checks[k], { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" },
              { opacity: 1, scale: 1, duration: 0.42, ease: "back.out(2)", immediateRender: false }, t);
          });
          tl.fromTo(br1.path, { attr: { stroke: "#8c8c8a" } }, { attr: { stroke: "#f2f2f0" }, duration: 0.4, immediateRender: false }, CK[3]);
          tl.fromTo(br2.path, { attr: { stroke: "#8c8c8a" } }, { attr: { stroke: "#f2f2f0" }, duration: 0.4, immediateRender: false }, CK[6]);

          // recap: the packet runs back and replays the strip on each spoken stage
          tl.fromTo(st, { p: 6 }, { p: -0.4, duration: 0.45, ease: "power2.inOut", onUpdate: redraw, immediateRender: false }, CK[6] + 0.1);
          RC.forEach(function (t, k) {
            tl.fromTo(st, { p: k === 0 ? -0.4 : k - 1 }, { p: k, duration: 0.3, ease: "power2.out", onUpdate: redraw, immediateRender: false }, t - 0.05);
            tl.fromTo(labels[k].on, { opacity: 0.72 }, { opacity: 1, duration: 0.15, immediateRender: false }, t);
            tl.fromTo(checks[k], { scale: 1.3 }, { scale: 1, duration: 0.35, ease: "power2.out", immediateRender: false }, t);
          });

          // ---- panel frame, tag, elapsed readout ---------------------------------------
          var frame = el("g", { id: "ch-frame", opacity: 0 }, svg);
          [[80, 870, 1, 1], [1000, 870, -1, 1], [80, 1540, 1, -1], [1000, 1540, -1, -1]].forEach(function (c) {
            el("path", { class: "corner", d: "M" + c[0] + " " + (c[1] + 46 * c[3]) + "V" + c[1] + "H" + (c[0] + 46 * c[2]) }, frame);
          });
          tl.fromTo(frame, { opacity: 0, scale: 1.03, svgOrigin: "540 1205" },
            { opacity: 1, scale: 1, duration: 0.45, ease: "power3.out" }, F[1]);

          var TAGS = [null];
          CUES.stages.forEach(function (s, k) { TAGS.push("STEP 0" + (k + 1) + " · " + s); });
          TAGS.push("COMPLETE FLOW", "COMPLETE FLOW");
          TAGS.forEach(function (txt, i) {
            if (!txt || (i > 0 && TAGS[i - 1] === txt)) return;
            var g = el("g", { opacity: 0 }, svg);
            var w = txt.length * 28 * 0.7 + 30;
            el("rect", { x: 110, y: 900, width: w, height: 50, rx: 7, class: "pill" }, g);
            el("text", { x: 125, y: 935, class: "tag-t" }, g).textContent = txt;
            tl.fromTo(g, { opacity: 0, x: -14 }, { opacity: 1, x: 0, duration: 0.35, ease: "power3.out", immediateRender: false }, F[i] + 0.15);
            var j = i + 1;
            while (j < TAGS.length && TAGS[j] === txt) j++;
            if (j < TAGS.length) tl.fromTo(g, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, F[j]);
          });

          var ro = el("text", { x: 970, y: 935, class: "readout", opacity: 0 }, svg);
          var cnt = { v: 0 };
          function setRO() { ro.textContent = "t ≈ " + Math.round(cnt.v) + " ms · typical"; }
          setRO();
          tl.fromTo(ro, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, ON[0] + 0.2);
          CUES.elapsed.forEach(function (v, k) {
            if (k === 0) return;
            tl.fromTo(cnt, { v: CUES.elapsed[k - 1] }, { v: v, duration: 0.6, ease: "power2.out", onUpdate: setRO, immediateRender: false }, ON[k] + 0.2);
          });
          tl.fromTo(ro, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, F[8]);
          var ro2 = el("text", { x: 970, y: 935, class: "readout", opacity: 0 }, svg);
          ro2.textContent = "≈ 450 ms total";
          tl.fromTo(ro2, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, F[8] + 0.2);

          // drop line from the active stage to the tag, during the steps only
          tl.fromTo([drop, dropDot], { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, ON[0] + 0.35);
          tl.fromTo([drop, dropDot], { opacity: 1 }, { opacity: 0, duration: 0.25, immediateRender: false }, F[8]);

          window.__timelines["chrome"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
