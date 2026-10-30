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
          // Google finds pages by following links from pages it knows, and from sitemaps sites send in.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg), top = el("g", {}, svg);
          var known = GS.page(top, 250, 1120, { label: "KNOWN PAGE" });
          // the link inside the known page lights up, and the arrow leaves from it
          var lk = el("path", { d: known.lines[1].getAttribute("d"), class: "gs-lnk", opacity: 0 }, known);
          var a1 = GS.arrow(lines, [326, 1120], [714, 1208], "ln-fg");
          var np = GS.page(top, 790, 1240, { lit: true, label: "NEW PAGE" });
          var sm = GS.sitemap(top, 250, 1395);
          var a2 = GS.arrow(lines, [374, 1392], [714, 1276], "ln-fg");
          GS.show(tl, lk, C.following - 0.15, 0.2);
          GS.drawArrow(tl, a1, C.following - 0.05, 0.4);
          GS.popIn(tl, np, C.links - 0.1);
          GS.pop(tl, sm, C.sitemaps - 0.15);
          GS.drawArrow(tl, a2, C.send - 0.15, 0.4);
          GS.punch(tl, np, C.send + 0.25, 1.06);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
