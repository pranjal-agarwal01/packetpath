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
          // One picture: you ask the phone book a question, it answers with a number.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          function box(x, label, sub) {
            var P = G.iso({ ox: x, oy: 1330, k: 1 });
            var g = el("g", {}, svg);
            G.wire(g, G.box(P, [-65, 0, -65], [130, 110, 130]));
            el("text", { x: x, y: 1440, class: "lab-fg mid" }, g).textContent = label;
            if (sub) el("text", { x: x, y: 1480, class: "lab mid" }, g).textContent = sub;
            return g;
          }
          var you = box(250, "YOU"), dns = box(830, "DNS", "PHONE BOOK");
          tl.fromTo(you, { opacity: 0 }, { opacity: 1, duration: 0.4 }, 0.15);
          tl.fromTo(dns, { opacity: 0 }, { opacity: 1, duration: 0.45 }, C.dns - 0.2);

          var line = el("path", { d: "M350 1262H730", class: "dash" }, svg);
          var dot = el("circle", { r: 9, class: "run", opacity: 0 }, svg);

          // the question
          var ask = G.bubble(svg, 150, 1090, "where's google.com?", { tail: "left", size: 32 });
          tl.fromTo(ask, { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.4, ease: "power2.out" }, C.asks);
          G.draw(tl, line, C.dns, 0.4);
          tl.fromTo(dot, { attr: { cx: 350, cy: 1262 }, opacity: 1 }, { attr: { cx: 730, cy: 1262 }, duration: 0.7, ease: "power1.inOut", immediateRender: false }, C.dns + 0.3);
          tl.fromTo(dot, { opacity: 1 }, { opacity: 0, duration: 0.15, immediateRender: false }, C.dns + 1.0);

          // the answer comes back
          tl.fromTo(ask, { opacity: 1 }, { opacity: 0, duration: 0.3, immediateRender: false }, C.ip - 0.35);
          var back = el("circle", { r: 9, class: "run", opacity: 0 }, svg);
          tl.fromTo(back, { attr: { cx: 730, cy: 1262 }, opacity: 1 }, { attr: { cx: 350, cy: 1262 }, duration: 0.6, ease: "power1.inOut", immediateRender: false }, C.ip - 0.2);
          tl.fromTo(back, { opacity: 1 }, { opacity: 0, duration: 0.15, immediateRender: false }, C.ip + 0.4);
          var reply = G.bubble(svg, 930, 1090, "142.250.80.46", { tail: "right", align: "end", size: 36 });
          tl.fromTo(reply, { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.4, ease: "power2.out" }, C.ip - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
