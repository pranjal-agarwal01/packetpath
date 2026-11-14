import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from epkit import EPS, write_frames, write_recap, write_close, configure_build, add_css
from kit import KIT, KIT_CSS

EP = "sd48-quiz-sql-nosql"

# Facts: Amazon's Dynamo paper (SOSP 2007, shopping cart example); Discord's "How Discord Stores Billions of
# Messages" (2017, Cassandra, partitioned by channel). Account names, keys and fields on screen are made-up examples.
SCENE = KIT + r'''// Episode 48's picture (a quiz): the two answers as cards, then one app per step with its answer pill.
var QS = (function () {
  var el = G.el;
  function answer(parent, text) {
    return G.pill(parent, 540, 1450, text, { align: "mid", size: 36, h: 62 });
  }
  function option(parent, cx, name, sub) {
    var g = K.card(parent, cx, 1150, 380, 170, null, { lit: true });
    K.txt(g, cx, 1150, name, "k-num");
    K.txt(g, cx, 1200, sub, "lab mid sm");
    return g;
  }
  // a small table card: title bar and three row lines
  function table(parent, cx, cy, name) {
    var g = el("g", {}, parent);
    el("rect", { x: cx - 110, y: cy - 60, width: 220, height: 120, rx: 10, class: "card-fg" }, g);
    el("path", { d: "M" + (cx - 110) + " " + (cy - 18) + "H" + (cx + 110), class: "ln" }, g);
    K.txt(g, cx, cy - 30, name, "lab-fg mid sm");
    [8, 30].forEach(function (d) { el("path", { d: "M" + (cx - 86) + " " + (cy + d) + "H" + (cx + 86), class: "k-l" }, g); });
    return g;
  }
  // a chat bubble of width w at (x, y)
  function bubble(parent, x, y, w, lit) {
    return el("rect", { x: x, y: y, width: w, height: 40, rx: 20, class: lit ? "card-fg" : "card" }, parent);
  }
  return { answer: answer, option: option, table: table, bubble: bubble };
})();
'''

FR = {}
FR["01-hook"] = dict(note="Hook (and the cover): SQL or NoSQL, five apps, you pick. Everything is on screen at frame 1.", body='''
          var a = QS.option(svg, 325, "SQL", "TABLES AND JOINS");
          var b = QS.option(svg, 755, "NOSQL", "KEYS, DOCUMENTS");
          var qs = [0, 1, 2, 3, 4].map(function (k) { return K.qmark(svg, 300 + k * 120, 1325); });
          var pick = G.pill(svg, 540, 1450, "5 APPS · YOU PICK", { align: "mid", size: 30, h: 54 });
          K.punch(tl, a, C.sql - 0.05, 1.05);
          K.punch(tl, b, C.nosql - 0.05, 1.05);
          qs.forEach(function (q, k) { K.punch(tl, q, C.five - 0.05 + k * 0.06, 1.15); });
          K.punch(tl, pick, C.pick - 0.05, 1.06);
''')
FR["02-bank"] = dict(note="One: a bank transfer. Money leaves one account and lands in another, together or not at all. SQL.", body='''
          var a = K.card(svg, 270, 1110, 300, 130, null, { lit: true });
          K.txt(a, 270, 1095, "ACCOUNT A", "lab-fg mid");
          var b = K.card(svg, 810, 1110, 300, 130, null, { lit: true });
          K.txt(b, 810, 1095, "ACCOUNT B", "lab-fg mid");
          var minus = K.txt(svg, 270, 1145, "− 100", "lab mid");
          var plus = K.txt(svg, 810, 1145, "+ 100", "lab mid");
          var ar = K.arrow(svg, [440, 1110], [640, 1110]);
          K.reveal(tl, minus, C.leaves - 0.1);
          K.drawArrow(tl, ar, C.leaves, 0.4);
          K.reveal(tl, plus, C.lands - 0.1);
          K.pop(tl, G.pill(svg, 540, 1300, "TOGETHER OR NOT AT ALL", { align: "mid", size: 28, h: 50, outline: true }), C.together - 0.12);
          K.popIn(tl, QS.answer(svg, "SQL"), C.sql - 0.12);
''')
FR["03-orders"] = dict(note="Two: an online store's orders, joining customers, products and payments. Usually SQL.", body='''
          var lines = el("g", {}, svg);
          var o = QS.table(svg, 540, 1180, "ORDERS");
          K.pop(tl, o, C.orders - 0.15);
          [[C.customers, 210, 1060, "CUSTOMERS"], [C.products, 870, 1060, "PRODUCTS"], [C.payments, 870, 1300, "PAYMENTS"]].forEach(function (r) {
            var t = QS.table(svg, r[1], r[2], r[3]);
            var l = K.seg(lines, [r[1] < 540 ? r[1] + 110 : r[1] - 110, r[2]], [r[1] < 540 ? 430 : 650, 1180], "ln-fg");
            K.pop(tl, t, r[0] - 0.12);
            G.draw(tl, l, K.at(r[0]), 0.3);
          });
          K.reveal(tl, K.txt(svg, 230, 1290, "JOINED BY IDS", "lab mid sm"), C.relations - 0.1);
          K.popIn(tl, QS.answer(svg, "USUALLY SQL"), C.usually - 0.12);
''')
FR["04-cart"] = dict(note="Three: a shopping cart, read and written by one key. Amazon's Dynamo paper is built around exactly that. NoSQL.", body='''
          var kv = K.sheet(svg, 180, 1040, 720, [{ t: "KEY    cart:user-42", c: "k-code" }, { t: "VALUE  [book, mug, lamp]", c: "k-code-d" }]);
          K.pop(tl, kv, C.cart - 0.15);
          K.punch(tl, kv.rows[0], C.key - 0.05, 1.04);
          K.reveal(tl, K.txt(svg, 540, 1270, "ONE KEY IN, ONE CART OUT", "lab-fg mid"), C.key + 0.1);
          K.pop(tl, G.pill(svg, 540, 1345, "AMAZON DYNAMO PAPER, 2007", { align: "mid", size: 24, h: 44, outline: true }), C.dynamo - 0.12);
          K.popIn(tl, QS.answer(svg, "NOSQL"), C.nosql - 0.12);
''')
FR["05-chat"] = dict(note="Four: billions of chat messages, fetched by channel. Discord stored theirs in Cassandra. NoSQL.", body='''
          var box = K.card(svg, 540, 1150, 560, 250, null, {});
          K.txt(svg, 540, 1060, "#GENERAL", "lab-fg mid sm");
          var bs = el("g", {}, svg);
          [[300, 1090, 300, 0], [480, 1145, 300, 1], [300, 1200, 240, 0]].forEach(function (b) { QS.bubble(bs, b[0], b[1], b[2], b[3]); });
          K.pop(tl, bs, C.billions - 0.15);
          K.reveal(tl, K.txt(svg, 540, 1325, "ONE CHANNEL = ONE PARTITION", "lab mid sm"), C.channel - 0.1);
          K.pop(tl, G.pill(svg, 540, 1380, "DISCORD · CASSANDRA", { align: "mid", size: 24, h: 44, outline: true }), C.discord - 0.12);
          K.popIn(tl, QS.answer(svg, "NOSQL"), C.nosql - 0.12);
''')
FR["06-catalog"] = dict(note="Five: a product catalog where every item has different fields. A document store fits. Often NoSQL.", body='''
          var a = K.sheet(svg, 140, 1040, 380, [{ t: "{ name: shirt", c: "k-code" }, { t: "  size: M", c: "k-code-d" }, { t: "  color: blue }", c: "k-code-d" }], { lh: 48 });
          var b = K.sheet(svg, 560, 1040, 380, [{ t: "{ name: novel", c: "k-code" }, { t: "  pages: 320", c: "k-code-d" }, { t: "  author: … }", c: "k-code-d" }], { lh: 48 });
          K.pop(tl, a, C.catalog - 0.15);
          K.pop(tl, b, C.different - 0.15);
          K.pop(tl, G.pill(svg, 540, 1330, "ONE DOCUMENT PER ITEM", { align: "mid", size: 24, h: 44, outline: true }), C.document - 0.12);
          K.popIn(tl, QS.answer(svg, "OFTEN NOSQL"), C.often - 0.12);
''')

CONFIG = '''
FRAMES = [
    ("f01-hook", "01-hook.html", {"quiz": "quiz", "sql": "sql", "nosql": "nosql", "five": "five", "pick": "pick"}, {}),
    ("f02-bank", "02-bank.html", {"one": "one", "bank": "bank", "transfer": "transfer", "money": "money",
                                  "leaves": "leaves", "lands": "lands", "together": "together", "sql": "sql"}, {}),
    ("f03-orders", "03-orders.html", {"two": "two", "orders": "orders", "joining": "joining",
                                      "customers": "customers", "products": "products", "payments": "payments",
                                      "relations": "relations", "usually": "usually", "sql": "sql"}, {}),
    ("f04-cart", "04-cart.html", {"three": "three", "cart": "cart", "key": "key", "dynamo": "dynamo",
                                  "exactly": "exactly", "nosql": "nosql"}, {}),
    ("f05-chat", "05-chat.html", {"four": "four", "billions": "billions", "chat": "chat", "channel": "channel",
                                  "discord": "discord", "cassandra": "cassandra", "nosql": "nosql"}, {}),
    ("f06-catalog", "06-catalog.html", {"five": "five", "catalog": "catalog", "every": "every",
                                        "different": "different", "fields": "fields", "document": "document",
                                        "often": "often", "nosql": "nosql"}, {}),
    ("f07-recap", "07-recap.html", {"joins": "joins", "sql": "sql", "scale": "scale", "nosql": "nosql",
                                    "right": "right"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n49": "forty-nine"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"quiz", "sql", "nosql", "five", "pick"},
    {"bank", "transfer", "together", "sql"},
    {"orders", "customers", "products", "payments", "relations", "sql"},
    {"cart", "key", "dynamo", "nosql"},
    {"billions", "chat", "channel", "discord", "cassandra", "nosql"},
    {"catalog", "different", "fields", "document", "nosql"},
    {"joins", "transactions", "sql", "scale", "key", "nosql", "right"},
    {"save", "follow", "part", "forty-nine"},
]

EPISODE = "48"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["BANK", "ORDERS", "CART", "CHAT", "ITEMS"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # the strip names the apps, not the answers, so it can show them from frame 1
# Step tag per frame (the recap and close share one).
TAGS = ["THE QUESTION"] + ["APP 0%d" % (k + 1) for k in range(5)] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("sql", 0), ("nosql", 2)]  # spoken name -> stage
'''

(EPS / EP / "src" / "scene.js").write_text(SCENE, encoding="utf-8")
write_frames(EP, FR)
write_recap(EP, ["TRANSACTIONS → SQL", "KEY LOOKUPS → NOSQL"], ["sql", "nosql"], "HOW MANY DID YOU GET RIGHT?", "right")
write_close(EP, 49, "forty-nine")
configure_build(EP, CONFIG)
add_css(EP, KIT_CSS)
print("ep48 templates written")
