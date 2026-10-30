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
          // More reads or more writes? Mostly reads: lean on caches and replicas.
          var C = CUES, el = G.el;
          var svg = document.getElementById("__ID__-svg");
          var tl = gsap.timeline({ paused: true });

          var r = el("g", {}, svg), w = el("g", {}, svg);
          el("text", { x: 130, y: 1130, class: "lab-fg" }, r).textContent = "READS";
          var mr = CQ.meter(r, 330, 1120, 600, 0.9);
          el("text", { x: 130, y: 1230, class: "lab-fg" }, w).textContent = "WRITES";
          var mw = CQ.meter(w, 330, 1220, 600, 0.1);
          el("text", { x: 930, y: 1290, class: "cq-note end" }, w).textContent = "(EXAMPLE)";
          CQ.pop(tl, r, C.reads - 0.15);
          CQ.grow(tl, mr, CQ.at(C.reads));
          CQ.pop(tl, w, C.writes - 0.15);
          CQ.grow(tl, mw, CQ.at(C.writes));
          CQ.pulse(tl, mr.fill, C.mostly - 0.05, 1.04);
          var lean = el("g", {}, svg);
          var p1 = G.pill(lean, 400, 1410, "CACHES", { align: "mid", size: 30, h: 54 });
          var p2 = G.pill(lean, 660, 1410, "REPLICAS", { align: "mid", size: 30, h: 54 });
          CQ.pop(tl, p1, C.caches - 0.12);
          CQ.pop(tl, p2, C.replicas - 0.12);

          G.seam(tl, document.getElementById("__ID__-pw"), C);
          window.__timelines["__ID__"] = tl;
        })();
      </script>
    </template>
  </body>
</html>
