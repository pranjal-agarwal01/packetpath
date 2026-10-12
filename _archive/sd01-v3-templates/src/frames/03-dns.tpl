<!doctype html>
<html>
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>
        /*__CSS__*/
        /*__PANEL__*/
        #root { position: absolute; inset: 0; }
        .run { fill: #f2f2f0; }
      </style>
      <div id="root" data-composition-id="__ID__" data-width="1080" data-height="1920">
        <div id="__ID__-pw" class="pw"><svg id="__ID__-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"></svg></div>
      </div>
      <script>
        /*__LIB__*/
        /*__CUES__*/
        (function () {
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });
          var lines = el("g", {}, svg);

          function node(x, y, label, labelY, size) {
            var s = size || 90, P = G.iso({ ox: x, oy: y, k: 1 });
            var B = G.box(P, [-s / 2, 0, -s / 2], [s, s * 0.85, s]);
            var g = el("g", {}, svg);
            G.wire(g, B);
            var h = el("g", { class: "hi", opacity: 0 }, svg);
            G.wire(h, B);
            var t = el("text", { x: x, y: labelY, class: "lab mid" }, svg);
            t.textContent = label;
            var ys = B.v.map(function (v) { return v[1]; }), top = Math.min.apply(null, ys), bot = Math.max.apply(null, ys);
            return { g: g, h: h, t: t, x: x, top: top, bot: bot, mid: (top + bot) / 2 };
          }
          var you = node(190, 1410, "YOU", 1500, 80);
          var res = node(450, 1410, "DNS RESOLVER", 1500);
          var book = [node(230, 1180, "ROOT", 1040), node(540, 1180, ".COM", 1040), node(850, 1180, "GOOGLE", 1040)];

          tl.fromTo([you.g, you.t, res.g, res.t], { opacity: 0, y: 18 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out", stagger: 0.06 }, 0.12);

          function hop(a, b, at, dur, cls) {
            var up = b.top < a.top;
            var x1 = a.x, y1 = up ? a.top + 10 : a.mid, x2 = b.x, y2 = up ? b.bot - 6 : b.mid;
            var p = el("path", { d: "M" + x1 + " " + y1 + "L" + x2 + " " + y2, class: cls || "dash" }, lines);
            G.draw(tl, p, at, dur);
            var d = el("circle", { r: 8, class: "run", opacity: 0 }, svg);
            tl.fromTo(d, { attr: { cx: x1, cy: y1 }, opacity: 1 }, { attr: { cx: x2, cy: y2 }, duration: dur, ease: "power2.inOut", immediateRender: false }, at);
            tl.fromTo(d, { opacity: 1 }, { opacity: 0, duration: 0.12, immediateRender: false }, at + dur);
            tl.fromTo(b.h, { opacity: 0 }, { opacity: 1, duration: 0.18, immediateRender: false }, at + dur - 0.05);
          }

          // "it asks DNS": you -> resolver
          tl.fromTo(you.h, { opacity: 0 }, { opacity: 1, duration: 0.2 }, C.asks - 0.1);
          hop(you, res, C.asks, 0.35);

          // "the internet's phone book": the directory it will search appears
          book.forEach(function (n, i) {
            tl.fromTo([n.g, n.t], { opacity: 0, y: -22 }, { opacity: 1, y: 0, duration: 0.4, ease: "back.out(1.6)" }, C.phone - 0.1 + i * 0.09);
          });

          // "Hey, where's google.com?"
          var ask = G.bubble(svg, 128, 1262, "where's google.com?", { tail: "left" });
          tl.fromTo(ask, { opacity: 0, scale: 0.5, transformOrigin: "10% 100%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.hey - 0.05);

          // the resolver looks it up, page by page
          hop(res, book[0], C.where + 0.1, 0.28);
          hop(res, book[1], C.where + 0.38, 0.28);
          hop(res, book[2], C.where + 0.66, 0.28);
          tl.fromTo([book[0].h, book[1].h], { opacity: 1 }, { opacity: 0, duration: 0.25, immediateRender: false }, C.replies);

          // "DNS replies with a number": the answer runs back
          var back1 = el("path", { d: "M" + book[2].x + " " + (book[2].bot - 6) + "L" + res.x + " " + (res.top + 10), class: "ln-fg" }, lines);
          G.draw(tl, back1, C.replies - 0.1, 0.3);
          var back2 = el("path", { d: "M" + res.x + " " + res.mid + "L" + you.x + " " + you.mid, class: "ln-fg" }, lines);
          G.draw(tl, back2, C.replies + 0.2, 0.25);
          tl.fromTo(ask, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, C.replies);

          var reply = G.bubble(svg, 608, 1372, "142.250.80.46", { tail: "left", size: 34 });
          tl.fromTo(reply, { opacity: 0, scale: 0.4, transformOrigin: "0% 100%" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2.2)" }, C.number - 0.05);
          var iplab = el("text", { x: 612, y: 1452, class: "lab-fg" }, svg);
          iplab.textContent = "IP ADDRESS";
          var ex = el("text", { x: 612, y: 1492, class: "lab" }, svg);
          ex.textContent = "EXAMPLE";
          tl.fromTo([iplab, ex], { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, C.ip);

          G.punches(tl, svg, [C.dns, C.number]);
          G.seam(tl, document.getElementById("__ID__-pw"), C, "up");
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
