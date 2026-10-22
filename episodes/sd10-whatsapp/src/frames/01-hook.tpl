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
          // Hook (and the cover): two phones, a server between them; the message never goes straight across.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg);
          var direct = el("path", { d: "M280 1290H800", class: "dash" }, lines);
          var dim = WA.routes(lines), lit = WA.routes(lines, "ln-fg");
          lit.setAttribute("opacity", 0);
          WA.server(top);
          WA.phone(top, WA.YOU, "YOU");
          WA.bubble(top, WA.YOU[0], WA.YOU[1]);
          WA.phone(top, WA.FRIEND, "FRIEND");
          var no = WA.cross(svg, 540, 1290);
          tl.fromTo(no, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.never);
          WA.show(tl, lit, C.route - 0.1, 0.35);
          G.pill(svg, 970, 925, "SIMPLIFIED", { align: "end", size: 22, outline: true, h: 40 });

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
