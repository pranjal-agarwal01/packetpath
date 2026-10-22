import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css

EP = "sd08-message-queues"

SCENE = r'''// Episode 08's pictures: an app, a queue drawn as a rail of order tickets, and workers that take tickets
// off the front. The app never talks to the workers directly.
var QU = (function () {
  var el = G.el;

  function card(parent, x, y, w, h, label, cls) {
    var g = el("g", {}, parent);
    el("rect", { x: x - w / 2, y: y - h / 2, width: w, height: h, rx: 12, class: cls || "card-fg" }, g);
    if (label) el("text", { x: x, y: y + 10, class: "lab-fg mid" }, g).textContent = label;
    return g;
  }
  // a phone outline; lines = text lines shown on its screen
  function phone(parent, x, y, w, h, lines) {
    var g = el("g", {}, parent);
    el("rect", { x: x - w / 2, y: y - h / 2, width: w, height: h, rx: 18, class: "card-fg" }, g);
    el("path", { d: "M" + (x - 16) + " " + (y - h / 2 + 16) + "H" + (x + 16), class: "ln" }, g);
    (lines || []).forEach(function (t, i) {
      el("text", { x: x, y: y + 34 + i * 34, class: "lab-fg mid" }, g).textContent = t;
    });
    return g;
  }
  function check(parent, x, y, r) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", {}, g), s = (r || 18) / 16;
    el("circle", { r: r || 18, class: "chk-c" }, i);
    el("path", { d: "M" + (-7 * s) + " " + (0.5 * s) + "L" + (-2 * s) + " " + (5.5 * s) + "L" + (7.5 * s) + " " + (-5 * s), class: "chk-m" }, i);
    return i;
  }
  // a worker: a box with a small gear
  function worker(parent, x, y, cls) {
    var g = el("g", cls ? { class: cls } : {}, parent);
    el("rect", { x: x - 100, y: y - 48, width: 200, height: 96, rx: 12, class: "wk" }, g);
    el("circle", { cx: x - 62, cy: y, r: 15, class: "gear" }, g);
    el("circle", { cx: x - 62, cy: y, r: 5, class: "gear" }, g);
    for (var k = 0; k < 8; k++) {
      var a = k * Math.PI / 4, c = Math.cos(a), s = Math.sin(a);
      el("path", { d: "M" + (x - 62 + c * 15).toFixed(1) + " " + (y + s * 15).toFixed(1) + "L" + (x - 62 + c * 21).toFixed(1) + " " + (y + s * 21).toFixed(1), class: "gear" }, g);
    }
    var t = el("text", { x: x + 28, y: y + 10, class: "lab-fg mid" }, g);
    t.textContent = "WORKER";
    if (cls === "dead") t.setAttribute("data-layout-allow-overlap", "");
    return g;
  }
  // the queue: an outlined rail with a label underneath
  function rail(parent, x0, x1, y, label) {
    var g = el("g", {}, parent);
    el("rect", { x: x0, y: y - 46, width: x1 - x0, height: 92, rx: 12, class: "card" }, g);
    if (label !== false) el("text", { x: (x0 + x1) / 2, y: y + 88, class: "lab mid" }, g).textContent = label || "QUEUE";
    return g;
  }
  // an order ticket, centred on (x, y)
  function ticket(parent, x, y, o) {
    o = o || {};
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", {}, g);
    el("rect", { x: -24, y: -32, width: 48, height: 64, rx: 6, class: "tkt" }, i);
    el("path", { d: "M-13 -14H13M-13 0H8M-13 14H11", class: "tkt-l" }, i);
    if (o.hidden) i.setAttribute("opacity", 0);
    return i;
  }
  // slide a ticket by (dx, dy) over d seconds at t
  function move(tl, node, from, to, t, d) {
    tl.fromTo(node, { x: from[0], y: from[1] }, { x: to[0], y: to[1], duration: d || 0.45, ease: "power2.inOut", immediateRender: false }, t);
  }
  function cross(parent, x, y) {
    var g = el("g", { transform: "translate(" + x + " " + y + ")" }, parent), i = el("g", { opacity: 0 }, g);
    el("circle", { r: 16, class: "x-c" }, i);
    el("path", { d: "M-6 -6L6 6M6 -6L-6 6", class: "x-m" }, i);
    return i;
  }
  function pop(tl, node, t) {
    tl.fromTo(node, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, t);
  }
  function show(tl, node, t, d) {
    tl.fromTo(node, { opacity: 0 }, { opacity: 1, duration: d || 0.2, immediateRender: false }, t);
  }
  function hide(tl, node, t, d) {
    tl.fromTo(node, { opacity: 1 }, { opacity: 0, duration: d || 0.2, immediateRender: false }, t);
  }
  function pulse(tl, node, t, s) {
    s = s || 1.1;
    tl.fromTo(node, { scale: 1, transformOrigin: "50% 50%" }, { scale: s, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(node, { scale: s, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.15);
  }
  return { card: card, phone: phone, check: check, worker: worker, rail: rail, ticket: ticket, move: move, cross: cross,
    pop: pop, show: show, hide: hide, pulse: pulse };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): the phone already says the order is placed; the work hasn't happened.", body='''
          var top = el("g", {}, svg);
          QU.phone(top, 270, 1240, 170, 270, ["ORDER", "PLACED"]);
          var ok = QU.check(top, 270, 1180, 24);
          var w = QU.worker(top, 760, 1250, "idle");
          var yet = G.pill(svg, 760, 1140, "WORK: NOT DONE YET", { align: "mid", size: 26, outline: true });
          QU.pulse(tl, ok, C.replies, 1.25);
          QU.pop(tl, yet, C.done - 0.1);
''')
FR["02-enqueue"] = dict(note="The app drops a ticket on a queue and replies to the user right away.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), mv = el("g", {}, svg);
          el("path", { d: "M222 1250H290", class: "ln" }, lines);
          el("path", { d: "M430 1250H480", class: "ln" }, lines);
          var ph = QU.phone(top, 170, 1250, 100, 170, []);
          QU.card(top, 360, 1250, 140, 92, "APP");
          QU.rail(top, 480, 940, 1250);
          var t = QU.ticket(mv, 0, 0);
          tl.set(t, { x: 360, y: 1250, opacity: 0 }, 0);
          tl.fromTo(t, { opacity: 0 }, { opacity: 1, duration: 0.15, immediateRender: false }, C.ticket - 0.15);
          QU.move(tl, t, [360, 1250], [880, 1250], C.ticket - 0.1, 0.6);
          var ok = QU.check(svg, 0, 0, 20);
          tl.set(ok, { x: 360, y: 1190, opacity: 0 }, 0);
          tl.fromTo(ok, { opacity: 0 }, { opacity: 1, duration: 0.15, immediateRender: false }, C.replies - 0.1);
          QU.move(tl, ok, [360, 1190], [170, 1235], C.replies - 0.05, 0.5);
          var placed = el("text", { x: 170, y: 1385, class: "lab-fg mid" }, svg);
          placed.textContent = "PLACED";
          QU.pop(tl, placed, C.away - 0.1);
''')
FR["03-workers"] = dict(note="Workers take tickets off the front of the queue one by one: the email, the stock.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), mv = el("g", {}, svg);
          QU.rail(top, 160, 620, 1240);
          QU.worker(top, 830, 1150);
          QU.worker(top, 830, 1360);
          var XS = [570, 500, 430, 360];
          var ts = XS.map(function (x) { return QU.ticket(mv, x, 1240); });
          // the front ticket goes to worker 1, the next one to worker 2; the line moves up each time
          QU.move(tl, ts[0], [0, 0], [190, -90], C.one - 0.2, 0.5);
          QU.hide(tl, ts[0], C.one + 0.3, 0.15);
          [1, 2, 3].forEach(function (k) { QU.move(tl, ts[k], [0, 0], [70, 0], C.one + 0.35, 0.35); });
          QU.move(tl, ts[1], [70, 0], [260, 120], C.email + 0.2, 0.5);
          QU.hide(tl, ts[1], C.email + 0.7, 0.15);
          [2, 3].forEach(function (k) { QU.move(tl, ts[k], [70, 0], [140, 0], C.email + 0.75, 0.35); });
          var a = G.pill(svg, 830, 1068, "SEND EMAIL", { align: "mid", size: 24 });
          var b = G.pill(svg, 830, 1452, "UPDATE STOCK", { align: "mid", size: 24 });
          QU.pop(tl, a, C.email - 0.1);
          QU.pop(tl, b, C.stock - 0.1);
''')
FR["04-spike"] = dict(note="A thousand orders at once: they wait in line, and the workers keep their own pace.", body='''
          var top = el("g", {}, svg), mv = el("g", {}, svg);
          QU.rail(top, 130, 650, 1250);
          QU.worker(top, 845, 1250);
          var XS = [600, 545, 490, 435, 380, 325, 270, 215];
          var ts = XS.map(function (x, k) {
            var t = QU.ticket(mv, x, 1250);
            tl.fromTo(t, { opacity: 0, y: -70 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, C.thousand - 0.15 + k * 0.09);
            return t;
          });
          // the worker takes one ticket at a time, at its own steady pace
          var step = 1.1;
          for (var k = 0; k < 3; k++) {
            var t0 = C.workers - 0.2 + k * step;
            QU.move(tl, ts[k], [55 * k, 0], [180, 0], t0, 0.45);
            QU.hide(tl, ts[k], t0 + 0.4, 0.12);
            for (var j = k + 1; j < ts.length; j++) QU.move(tl, ts[j], [55 * k, 0], [55 * (k + 1), 0], t0 + 0.45, 0.3);
          }
          var wait = G.pill(svg, 540, 1440, "THEY WAIT IN LINE", { align: "mid", size: 28 });
          QU.pop(tl, wait, C.line - 0.1);
''')
FR["05-retry"] = dict(note="A worker crashes mid-job; the ticket stays until the job is done, so another worker retries it.", body='''
          var top = el("g", {}, svg), mv = el("g", {}, svg);
          QU.rail(top, 140, 560, 1250);
          var w1 = QU.worker(top, 820, 1150);
          var w1d = QU.worker(top, 820, 1150, "dead");
          w1d.setAttribute("opacity", 0);
          QU.worker(top, 820, 1360);
          [440, 370, 300].forEach(function (x) { QU.ticket(mv, x, 1250); });
          var job = QU.ticket(mv, 0, 0);
          tl.set(job, { x: 686, y: 1150 }, 0);
          tl.fromTo(w1d, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.crashes - 0.05);
          var no = QU.cross(svg, 916, 1104);
          tl.fromTo(no, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.crashes + 0.05);
          // the unfinished ticket goes back to the front of the queue...
          QU.move(tl, job, [686, 1150], [510, 1250], C.removed - 0.1, 0.55);
          var kept = G.pill(svg, 350, 1110, "NOT REMOVED UNTIL DONE", { align: "mid", size: 24, outline: true });
          QU.pop(tl, kept, C.until - 0.1);
          // ...and another worker picks it up
          QU.move(tl, job, [510, 1250], [686, 1360], C.retries - 0.3, 0.55);
          var ok = QU.check(svg, 916, 1314, 16);
          tl.fromTo(ok, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.retries + 0.35);
''')
FR["06-decouple"] = dict(note="The app never calls the workers directly, so each side scales on its own.", body='''
          var lines = el("g", {}, svg), top = el("g", {}, svg), more = el("g", {}, svg);
          var Y = 1220;
          el("path", { d: "M290 " + Y + "H345M735 " + Y + "H760", class: "ln" }, lines);
          var direct = el("path", { d: "M220 1174C320 1020 760 1020 860 1174", class: "dash", opacity: 0 }, lines);
          QU.card(top, 220, Y, 140, 92, "APP");
          QU.rail(top, 345, 735, Y, false);
          [690, 630, 570, 510].forEach(function (x) { QU.ticket(top, x, Y); });
          el("text", { x: 540, y: Y + 88, class: "lab mid" }, top).textContent = "QUEUE";
          QU.worker(top, 860, Y);
          var cut = QU.cross(svg, 540, 1059);
          tl.fromTo(direct, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, C.never - 0.1);
          tl.fromTo(cut, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, C.directly - 0.05);
          // each side grows on its own: another app, another worker
          var a2 = QU.card(more, 220, 1345, 140, 92, "APP");
          var w2 = QU.worker(more, 860, 1345);
          a2.setAttribute("opacity", 0); w2.setAttribute("opacity", 0);
          tl.fromTo(a2, { opacity: 0, y: -30 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out", immediateRender: false }, C.scales - 0.15);
          tl.fromTo(w2, { opacity: 0, y: -30 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out", immediateRender: false }, C.scales + 0.15);
          var own = G.pill(svg, 540, 1462, "EACH SIDE SCALES ON ITS OWN", { align: "mid", size: 28 });
          QU.pop(tl, own, C.own - 0.15);
''')

CSS = '''
.wk { fill: #0b0b0b; stroke: #f2f2f0; stroke-width: 2.6; }
.gear { fill: none; stroke: #c9c9c7; stroke-width: 3; stroke-linecap: round; }
.idle .wk { stroke: #6e6e6c; }
.idle .gear { stroke: #5e5e5c; }
.idle text { fill: #8c8c8a; }
.dead .wk { stroke: #6e6e6c; stroke-dasharray: 7 9; }
.dead .gear { stroke: #3c3c3a; }
.dead text { fill: #6e6e6c; }
.tkt { fill: #f2f2f0; }
.tkt-l { stroke: #050505; stroke-width: 4; stroke-linecap: round; fill: none; }
'''

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"replies": "replies", "before": "before", "work": "work", "done": "done",
                                  "trick": "trick"}, {}),
    ("f02-enqueue", "02-enqueue.html", {"tap": "tap", "order": "order", "drops": "drops", "ticket": "ticket",
                                        "queue": "queue", "replies": "replies", "away": "away"}, {}),
    ("f03-workers", "03-workers.html", {"workers": "workers", "tickets": "tickets", "one": "one", "email": "email",
                                        "stock": "stock"}, {}),
    ("f04-spike", "04-spike.html", {"thousand": "thousand", "wait": "wait", "line": "line", "workers": "workers",
                                    "pace": "pace"}, {}),
    ("f05-retry", "05-retry.html", {"worker": "worker", "crashes": "crashes", "removed": "removed", "until": "until",
                                    "another": "another", "retries": "retries"}, {}),
    ("f06-decouple", "06-decouple.html", {"never": "never", "calls": "calls", "directly": "directly",
                                          "scales": "scales", "own": "own"}, {}),
    ("f07-recap", "07-recap.html", {"ticket": "ticket", "worker": "worker", "retry": "retry", "catches": "catches"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow", "nine": "nine"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"replies", "before", "work", "done"},
    {"order", "ticket", "queue", "replies"},
    {"workers", "tickets", "queue", "email", "stock"},
    {"thousand", "wait", "line", "pace"},
    {"crashes", "removed", "until", "another", "retries"},
    {"never", "directly", "scales", "own"},
    {"ticket", "worker", "retry", "first", "catches"},
    {"save", "follow", "part", "nine"},
]

EPISODE = "08"
STAGES = ["ENQUEUE", "WORKERS", "SPIKE", "RETRY", "DECOUPLE"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
# Step tag per frame (the recap and close share one).
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(STAGES)] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("ticket", 0), ("worker", 1), ("retry", 3)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["TICKET", "WORKER", "RETRY"], ["ticket", "worker", "retry"], "REPLY FIRST, WORK CATCHES UP", "catches")
write_close(EP, 9, "nine")
configure_build(EP, CONFIG)
add_css(EP, CSS)
print("ep08 templates written")
