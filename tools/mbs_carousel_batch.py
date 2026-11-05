"""Print the Claude in Chrome steps that schedule one carousel in Meta Business Suite, as browser_batch action lists.

    python tools/mbs_carousel_batch.py <episode> <YYYY-MM-DD> <1pm|10pm> <tabId>

Run the first list: it opens the post composer, checks that "Post it in" says packetpath1210, patches the file input
with mbs_file_input.js and clicks "Add photos/videos". Then `file_upload` the eight printed slides, in order, to the
ref its `find` returns, and run the second list. That one waits for the eight 1080x1350 photos, reads each one's
progress rail to prove they are slides 1-8 in order, pastes caption.txt into the Draft.js caption box (role
combobox) and checks it line by line, turns on "Set the date and time", picks the day, types the time, and clicks
the final Schedule only when the photos, caption, date and time all check out and Boost is off. A failed check
throws and stops the batch before that click.

The day is picked by its number and year (Chrome's translate rewrites the labels), and the time fields by position.
"Your post is scheduled" opens with a Boost upsell: leave it. Content -> Scheduled lists the carousel as a "Photo"
row; reload it if the new one is missing. Run select_browser again first if the tab has dropped out of the group.

If the last step returns scheduled: false, the composer may still say "Your post is being scheduled". Never click
Schedule again. Leave by the left menu's Content link (an in-app route, so no Chrome "Leave site?" dialog); in the
page's own "leave page?" modal the discard button is the one that isn't "Continue editing" (translate has called it
"Do not change"). Then look for the slot in Content -> Scheduled, and run the three steps again only if it's missing.
"""
import json
import sys
from datetime import date
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

URL = "https://business.facebook.com/latest/composer/?asset_id=714584051731573&business_id=1049036477372660"
SHARE = r"/(Post it in|Post here|यहाँ पोस्ट करें)[\s\S]{0,60}packetpath1210/"

ATTACH = r"""
if (!__SHARE__.test(document.body.innerText)) throw new Error('Post it in is not packetpath1210: ' + document.body.innerText.slice(0, 200));
const b = [...document.querySelectorAll('[role=button], button')].filter(e => /^(Add photos\/videos|फ़ोटो\/वीडियो जोड़ें)$/.test(e.innerText.trim()));
if (b.length !== 1) throw new Error('Add photos/videos buttons: ' + b.length);
b[0].click(); await new Promise(r => setTimeout(r, 800));
({ share: 'packetpath1210', input: !!window.__ppInput })"""

FILL = r"""await (async () => {
const C = __C__, Y = __Y__, M = __M__, D = __D__;
window.__ppCaption = C;
const w = ms => new Promise(res => setTimeout(res, ms));
const T = () => document.body.innerText;
const r = {};
for (let i = 0; i < 60 && (T().match(/1080 x 1350/g) || []).length < 8; i++) await w(500);
r.photos = (T().match(/1080 x 1350/g) || []).length;
r.share = __SHARE__.test(T());
if (r.photos !== 8 || !r.share) throw new Error('not ready ' + JSON.stringify(r));
const seen = [];
for (const img of document.querySelectorAll('img')) if (img.naturalWidth === 1080 && img.naturalHeight === 1350 && !seen.includes(img.src)) seen.push(img.src);
r.order = [];
for (const src of seen.slice(0, 8)) {
  const bmp = await createImageBitmap(await (await fetch(src)).blob());
  const g = new OffscreenCanvas(bmp.width, bmp.height).getContext('2d'); g.drawImage(bmp, 0, 0);
  r.order.push(1 + [250, 365, 480, 595, 710, 825, 940].filter(x => g.getImageData(x, 132, 1, 1).data[0] > 180).length);
}
if (r.order.join() !== '1,2,3,4,5,6,7,8') throw new Error('slides out of order ' + JSON.stringify(r));
const boxes = [...document.querySelectorAll('[contenteditable=true]')].filter(e => e.querySelector('[data-block=true]'));
if (boxes.length !== 1 || boxes[0].textContent.length !== 0) throw new Error('caption box not empty or not found ' + boxes.length);
const box = boxes[0];
box.focus();
const span = box.querySelector('[data-block=true] span[data-offset-key]');
const rg = document.createRange(); rg.setStart(span, 0); rg.collapse(true);
const sel = getSelection(); sel.removeAllRanges(); sel.addRange(rg);
await w(400);
const dt = new DataTransfer(); dt.setData('text/plain', C);
box.dispatchEvent(new ClipboardEvent('paste', { clipboardData: dt, bubbles: true, cancelable: true }));
await w(1500);
const lines = C.split('\n');
const bl = [...box.querySelectorAll('[data-block=true]')].map(b => b.textContent);
if (!(bl.length === lines.length && bl.every((t, i) => t === lines[i]))) throw new Error('caption has ' + bl.length + ' lines or differs, want ' + lines.length);
const sw = [...document.querySelectorAll('input[type=checkbox]')].find(s => /date and time|तारीख/.test(s.getAttribute('aria-label') || ''));
if (!sw) throw new Error('no "Set the date and time" switch');
if (!sw.checked && sw.getAttribute('aria-checked') !== 'true') { sw.click(); await w(1500); }
let di = null;
for (let i = 0; i < 20 && !(di = document.querySelector('input[placeholder="dd-mm-yyyy"]')); i++) await w(500);
if (!di) throw new Error('no date field after the switch');
di.click(); di.focus(); await w(1200);
const days = [...document.querySelectorAll('[role=button][aria-label], [role=gridcell][aria-label], td[aria-label]')].filter(e => { const l = e.getAttribute('aria-label'); return l.includes(String(Y)) && new RegExp('(^|\\D)' + D + '(\\D|$)').test(l.replace(String(Y), '')) && e.getAttribute('aria-disabled') !== 'true'; });
if (days.length !== 1) throw new Error('day ' + D + ' matches ' + JSON.stringify(days.map(e => e.getAttribute('aria-label'))));
days[0].click(); await w(1000);
r.date = di.value;
if (!new RegExp('^0?' + D + '-0?' + M + '-' + Y + '$').test(di.value.trim()) && !new RegExp('^0?' + D + ' \\S+ ' + Y + '$').test(di.value.trim())) throw new Error('date field says ' + di.value);
return r;
})()"""

SCHEDULE = r"""await (async () => {
const C = window.__ppCaption, Y = __Y__, D = __D__, WANT = '__WANT__';
if (!C) throw new Error('no caption from the fill step');
const w = ms => new Promise(res => setTimeout(res, ms));
const T = document.body.innerText;
const lines = C.split('\n');
const bl = [...document.querySelectorAll('[contenteditable=true] [data-block=true]')].map(b => b.textContent);
const di = document.querySelector('input[placeholder="dd-mm-yyyy"]');
const boost = [...document.querySelectorAll('input[type=checkbox]')].find(s => /Boost|बूस्ट/.test(s.getAttribute('aria-label') || ''));
const r = { share: __SHARE__.test(T), photos: (T.match(/1080 x 1350/g) || []).length,
  caption: bl.length === lines.length && bl.every((t, i) => t === lines[i]), date: di.value.trim(),
  time: [...document.querySelectorAll('[role=spinbutton]')].map(s => s.getAttribute('aria-valuenow')).join(','),
  boostOff: !!boost && !boost.checked && boost.getAttribute('aria-checked') !== 'true' };
const fin = [...document.querySelectorAll('[role=button], button')].filter(e => /^(Schedule|शेड्यूल करें|शेड्यूल)$/.test(e.innerText.trim())).map(e => ({ e, y: e.getBoundingClientRect().y, dis: e.getAttribute('aria-disabled') })).sort((a, b) => b.y - a.y)[0];
const ok = r.share && r.photos === 8 && r.caption && r.time === WANT && r.boostOff && new RegExp('^0?' + D + '[- ]\\S+[- ]' + Y + '$').test(r.date) && fin && fin.dis !== 'true';
if (!ok) throw new Error('not scheduling ' + JSON.stringify(r));
fin.e.click();
for (let i = 0; i < 40 && !/Your post is scheduled|पोस्ट शेड्यूल हो गई/.test(document.body.innerText); i++) await w(500);
r.scheduled = /Your post is scheduled|पोस्ट शेड्यूल हो गई/.test(document.body.innerText);
r.dialog = [...document.querySelectorAll('[role=dialog]')].map(d => d.innerText.trim().slice(0, 80)).filter(Boolean);
return r;
})()"""


def fill(js, **values):
    for k, v in values.items():
        js = js.replace(f"__{k}__", str(v))
    return js


n, day, slot, tab = int(sys.argv[1]), date.fromisoformat(sys.argv[2]), sys.argv[3].lower(), int(sys.argv[4])
if slot not in ("1pm", "10pm"):
    sys.exit("the slot is 1pm or 10pm")
post = Path(__file__).resolve().parent.parent / "posts" / f"sd{n}" / "carousel"
slides = [post / f"{i:02d}.png" for i in range(1, 9)]
if not all(s.exists() for s in slides):
    sys.exit(f"missing slides in {post}; run python tools/carousel.py sd{n}")
caption = json.dumps((post / "caption.txt").read_text(encoding="utf-8").strip(), ensure_ascii=False)
patch = (Path(__file__).with_name("mbs_file_input.js")).read_text(encoding="utf-8").rstrip().rstrip(";") + ";"

js = lambda text: {"name": "javascript_tool", "input": {"action": "javascript_exec", "tabId": tab, "text": text}}
typed = lambda text, what: {"name": "computer", "input": {"action": "type", "text": text, "tabId": tab, "action_summary": what}}
focus = lambda i: js("const s = document.querySelectorAll('[role=spinbutton]')[%d]; s.focus(); "
                     "if (document.activeElement !== s) throw new Error('time field %d'); 'focused'" % (i, i))
hour = "01" if slot == "1pm" else "10"

attach = [
    {"name": "navigate", "input": {"url": URL, "tabId": tab}},
    {"name": "computer", "input": {"action": "wait", "duration": 5, "tabId": tab}},
    js(patch + fill(ATTACH, SHARE=SHARE)),
    {"name": "find", "input": {"query": "pp video file input", "tabId": tab}},
]
finish = [
    {"name": "computer", "input": {"action": "wait", "duration": 2, "tabId": tab}},
    js(fill(FILL, C=caption, Y=day.year, M=day.month, D=day.day, SHARE=SHARE)),
    focus(0), typed(hour, f"Sets the schedule hour to {hour}"),
    focus(1), typed("00", "Sets the schedule minutes to 00"),
    focus(2), typed("P", "Sets the schedule time to PM"),
    js(fill(SCHEDULE, Y=day.year, D=day.day, WANT=f"{int(hour)},0,1", SHARE=SHARE)),
]
print(f"# sd{n} carousel: {day:%a} {day.day} {day:%b %Y}, {'1:00 PM' if slot == '1pm' else '10:00 PM'} IST")
print("# 1. browser_batch")
print(json.dumps(attach, ensure_ascii=False))
print("# 2. file_upload these paths, in this order, to the ref that find returned")
print(json.dumps([str(s) for s in slides]))
print("# 3. browser_batch")
print(json.dumps(finish, ensure_ascii=False))
