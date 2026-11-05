"""Print the Claude in Chrome steps that schedule one reel in Meta Business Suite, as browser_batch action lists.

    python tools/mbs_reel_batch.py <episode> <YYYY-MM-DD> <9am|7pm> <tabId>

Run the first list: it opens the composer, checks that "Share here" says packetpath1210, patches the file input with
mbs_file_input.js and clicks Add video. Then `file_upload` the printed mp4 to the ref its `find` returns, and run the
second list. That one pastes caption.txt into the composer's Draft.js caption box and checks it line by line, clicks
Move forward twice, picks Schedule, the day and the time, waits for "No copyright issues found", and clicks the final
Schedule only when the date, time and copyright checks all pass. A failed check throws and stops the batch before
that click.

Chrome's translate flips the composer between English and Hindi mid-run and rewrites aria-labels too, so buttons are
matched in both languages, the day by its number and the year (the month is checked in the date field), and the time
fields by position. The day has to be in the month the date picker opens on, or the batch stops. Right after the
click, Content -> Scheduled may not list the new reel until the page is reloaded.
"""
import json
import sys
from datetime import date
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

URL = "https://business.facebook.com/latest/reels_composer/?asset_id=714584051731573&business_id=1049036477372660"

ATTACH = r"""
if (!/(Share here|यहाँ शेयर करें)[\s\S]{0,60}packetpath1210/.test(document.body.innerText)) throw new Error('Share here is not packetpath1210: ' + document.body.innerText.slice(0, 200));
const b = [...document.querySelectorAll('[role=button], button')].filter(e => /^(Add video|वीडियो जोड़ें)$/.test(e.innerText.trim()));
b[0].click(); await new Promise(r => setTimeout(r, 800));
({ share: 'packetpath1210', input: !!window.__ppInput })"""

FILL = r"""await (async () => {
const N = __N__, C = __C__, Y = __Y__, M = __M__, D = __D__;
const w = ms => new Promise(res => setTimeout(res, ms));
const T = () => document.body.innerText;
const r = { ep: N };
const up = new RegExp('packet-path-sd' + N + '\\.mp4[\\s\\S]{0,40}100%');
for (let i = 0; i < 50 && !up.test(T()); i++) await w(500);
r.uploaded = up.test(T());
r.share = /(Share here|यहाँ शेयर करें)[\s\S]{0,60}packetpath1210/.test(T());
const box = document.querySelector('[contenteditable=true][role=textbox]');
r.emptyBefore = !!box && box.textContent.length === 0;
if (!r.uploaded || !r.share || !r.emptyBefore) throw new Error('not ready ' + JSON.stringify(r));
box.focus();
const span = box.querySelector('[data-block=true] span[data-offset-key]');
const rg = document.createRange(); rg.setStart(span, 0); rg.collapse(true);
const sel = getSelection(); sel.removeAllRanges(); sel.addRange(rg);
await w(400);
const dt = new DataTransfer(); dt.setData('text/plain', C);
box.dispatchEvent(new ClipboardEvent('paste', { clipboardData: dt, bubbles: true, cancelable: true }));
await w(1200);
const lines = C.split('\n');
const bl = [...box.querySelectorAll('[data-block=true]')].map(b => b.textContent);
if (!(bl.length === lines.length && bl.every((t, i) => t === lines[i]))) throw new Error('caption has ' + bl.length + ' lines or differs, want ' + lines.length);
const fwd = async () => { const c = [...document.querySelectorAll('[role=button], button')].filter(e => /^(Move forward|आगे बढ़ें)$/.test(e.innerText.trim())); c[c.length - 1].click(); await w(2500); };
await fwd(); await fwd();
const opt = [...document.querySelectorAll('[role=button]')].find(e => /^(Schedule|शेड्यूल करें|शेड्यूल)$/.test(e.innerText.trim()) && e.getBoundingClientRect().y < 300);
if (!opt) throw new Error('no Schedule option');
opt.click(); await w(1500);
const di = document.querySelector('input[placeholder="dd-mm-yyyy"]');
di.click(); di.focus(); await w(1200);
const days = [...document.querySelectorAll('[role=button][aria-label]')].filter(e => { const l = e.getAttribute('aria-label'); return l.includes(String(Y)) && new RegExp('(^|\\D)' + D + '(\\D|$)').test(l.replace(String(Y), '')) && e.getAttribute('aria-disabled') !== 'true'; });
if (days.length !== 1) throw new Error('day ' + D + ' matches ' + JSON.stringify(days.map(e => e.getAttribute('aria-label'))));
days[0].click(); await w(1000);
r.date = di.value;
if (!new RegExp('^0?' + D + '-0?' + M + '-' + Y + '$').test(di.value.trim())) throw new Error('date field says ' + di.value);
return r;
})()"""

SCHEDULE = r"""await (async () => {
const Y = __Y__, D = __D__, WANT = '__WANT__';
const w = ms => new Promise(res => setTimeout(res, ms));
const T = () => document.body.innerText;
const cp = () => { const t = T(); if (/No copyright issues found/i.test(t)) return true; return (t.match(/[^\n]*कॉपीराइट[^\n]*/g) || []).some(s => /कोई/.test(s) && /नहीं/.test(s)); };
for (let i = 0; i < 40 && !cp(); i++) await w(500);
const di = document.querySelector('input[placeholder="dd-mm-yyyy"]');
const r = { copyright: cp(), date: di.value, time: [...document.querySelectorAll('[role=spinbutton]')].map(s => s.getAttribute('aria-valuenow')).join(',') };
const fin = [...document.querySelectorAll('[role=button], button')].filter(e => /^(Schedule|शेड्यूल करें|शेड्यूल)$/.test(e.innerText.trim())).map(e => ({ e, y: e.getBoundingClientRect().y, dis: e.getAttribute('aria-disabled') })).sort((a, b) => b.y - a.y)[0];
const ok = r.copyright && r.time === WANT && new RegExp('^0?' + D + '[- ]\\S+[- ]' + Y + '$').test(di.value.trim()) && fin && fin.y > 400 && fin.dis !== 'true';
if (!ok) throw new Error('not scheduling ' + JSON.stringify(r));
fin.e.click(); await w(6000);
r.scheduled = true;
return r;
})()"""


def fill(js, **values):
    for k, v in values.items():
        js = js.replace(f"__{k}__", str(v))
    return js


n, day, slot, tab = int(sys.argv[1]), date.fromisoformat(sys.argv[2]), sys.argv[3].lower(), int(sys.argv[4])
if slot not in ("9am", "7pm"):
    sys.exit("the slot is 9am or 7pm")
am = slot == "9am"
post = Path(__file__).resolve().parent.parent / "posts" / f"sd{n}"
caption = (post / "caption.txt").read_text(encoding="utf-8").strip()
patch = (Path(__file__).with_name("mbs_file_input.js")).read_text(encoding="utf-8").rstrip().rstrip(";") + ";"

js = lambda text: {"name": "javascript_tool", "input": {"action": "javascript_exec", "tabId": tab, "text": text}}
typed = lambda text, what: {"name": "computer", "input": {"action": "type", "text": text, "tabId": tab, "action_summary": what}}
focus = lambda i: js("const s = document.querySelectorAll('[role=spinbutton]')[%d]; s.focus(); "
                     "if (document.activeElement !== s) throw new Error('time field %d'); 'focused'" % (i, i))
hour = "09" if am else "07"

attach = [
    {"name": "navigate", "input": {"url": URL, "tabId": tab}},
    {"name": "computer", "input": {"action": "wait", "duration": 5, "tabId": tab}},
    js(patch + ATTACH),
    {"name": "find", "input": {"query": "pp video file input", "tabId": tab}},
]
finish = [
    {"name": "computer", "input": {"action": "wait", "duration": 3, "tabId": tab}},
    js(fill(FILL, N=n, C=json.dumps(caption, ensure_ascii=False), Y=day.year, M=day.month, D=day.day)),
    focus(0), typed(hour, f"Sets the schedule hour to {hour}"),
    focus(1), typed("00", "Sets the schedule minutes to 00"),
    focus(2), typed("A" if am else "P", f"Sets the schedule time to {'AM' if am else 'PM'}"),
    js(fill(SCHEDULE, Y=day.year, D=day.day, WANT=f"{9 if am else 7},0,{0 if am else 1}")),
]
print(f"# sd{n}: {day:%a} {day.day} {day:%b %Y}, {'9:00 AM' if am else '7:00 PM'} IST")
print("# 1. browser_batch")
print(json.dumps(attach, ensure_ascii=False))
print(f"# 2. file_upload {post / f'packet-path-sd{n}.mp4'} to the ref that find returned")
print("# 3. browser_batch")
print(json.dumps(finish, ensure_ascii=False))
