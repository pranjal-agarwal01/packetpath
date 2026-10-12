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
          // Tables link to each other, so one query can join users to their orders.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var lines = el("g", {}, svg);
          var u = SQ.table(svg, 130, 1060, [90, 200], ["id", "name"], [["1", "Asha"], ["2", "Ravi"]], "USERS");
          var o = SQ.table(svg, 560, 1060, [150, 210], ["order", "user_id"], [["501", "1"], ["502", "2"], ["503", "1"]], "ORDERS");
          // order rows 501 and 503 point at user 1
          var links = [[0, 0], [2, 0], [1, 1]].map(function (p) {
            var oy = 1060 + 58 * (p[0] + 1) + 29, uy = 1060 + 58 * (p[1] + 1) + 29;
            return el("path", { d: "M720 " + oy + "C640 " + oy + " 500 " + uy + " 420 " + uy, class: p[1] === 0 ? "ln-fg" : "ln-dim", fill: "none" }, lines);
          });
          links.forEach(function (l, i) { G.draw(tl, l, C.link + i * 0.12, 0.45); });
          [u.rows[0], o.rows[0], o.rows[2]].forEach(function (r, i) {
            tl.fromTo(r.hi, { opacity: 0 }, { opacity: 1, duration: 0.2 }, C.join + i * 0.08);
          });
          var res = G.pill(svg, 540, 1440, "JOIN: Asha → orders 501, 503", { align: "mid", size: 28 });
          SQ.pop(tl, res, C.orders - 0.1);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
