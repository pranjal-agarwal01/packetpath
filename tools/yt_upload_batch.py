"""Print the Claude in Chrome browser_batch that uploads and schedules one Packet Path Short in YouTube Studio.

    python tools/yt_upload_batch.py <episode> "<Mon D, YYYY>" "<9:00 AM|7:00 PM>" <tabId>
    python tools/yt_upload_batch.py 79 "Dec 15, 2026" "9:00 AM" 1896772675
    python tools/yt_upload_batch.py 47 "Dec 11, 2026" "1:00 PM" 1896772675 --catchup   # late upload: drops "Part N drops ..."

The tab must already show "Your channel: Packet Path" (CLAUDE.md, "YouTube channel switch"). The batch:
- opens the upload dialog and finds the file input. Its ref was ref_201 every time on 2026-12-10; if find returns
  another ref, the file_upload item fails before anything is saved, so fix the ref and run it again.
- uploads posts/sdNN/packet-path-sdNN.mp4.
- sets the title (youtube-title.txt) and description (caption.txt) with execCommand and reads both back.
- answers not made for kids, no paid promotion and no altered content, then clicks Next three times.
- opens Schedule and types the date and time into fields it finds by script (the date picker opens above or below
  the field depending on the scroll, so screen coordinates are not reliable).
- reads the date and time back and clicks Schedule only if both match; otherwise it throws and nothing is scheduled.
The last item returns the "Video scheduled" / "Video processing" text and the shorts link. Read the link from the
dialog, then confirm every row in Content -> Shorts (Visibility column says Scheduled with the date).
Scheduled Episodes 69-78 on 2026-12-10.
"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
n, day, tm, TAB = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
post = Path(__file__).resolve().parent.parent / "posts" / f"sd{n}"
T = (post / "youtube-title.txt").read_text(encoding="utf-8").strip()
D = (post / "caption.txt").read_text(encoding="utf-8").strip()
if "--catchup" in sys.argv:
    # a late upload: its "Part N drops tonight/tomorrow." promise is long past, so drop that sentence
    D = re.sub(r" ?Part [a-z-]+ drops (tonight|tomorrow)\.", "", D)
URL = "https://studio.youtube.com/channel/UC_BEMVff3QcWWTSUoh_2Anw/videos/upload?d=ud"

FILL = r"""await (async () => {
const T = %s, D = %s;
const w = ms => new Promise(r => setTimeout(r, ms));
const dlg = () => document.querySelector('ytcp-uploads-dialog');
for (let i = 0; i < 60 && !(dlg() && dlg().querySelectorAll('#textbox').length >= 2); i++) await w(500);
if (!/Your channel[\s\S]{0,40}Packet Path/.test(document.body.innerText)) throw new Error('channel is not Packet Path');
const [t, d] = dlg().querySelectorAll('#textbox');
t.focus(); document.execCommand('selectAll'); document.execCommand('insertText', false, T); await w(400);
d.focus(); document.execCommand('selectAll'); document.execCommand('insertText', false, D); await w(600);
const r = n => { const e = dlg().querySelector('[name=' + n + ']'); if (!e) return 'missing ' + n; e.click(); return 'ok'; };
const out = { kids: r('VIDEO_MADE_FOR_KIDS_NOT_MFK') };
const more = [...dlg().querySelectorAll('ytcp-button, button')].find(b => /^Show more$/i.test(b.innerText.trim()));
if (more) { more.click(); await w(1200); }
out.paid = r('VIDEO_PAID_PRODUCT_PLACEMENT_NO');
out.ai = r('VIDEO_HAS_ALTERED_CONTENT_NO');
await w(500);
out.title = t.innerText.trim(); out.titleOk = out.title === T;
out.descLen = d.innerText.trim().length; out.want = D.length;
if (!out.titleOk || out.descLen !== out.want || /missing/.test(out.kids + out.paid + out.ai)) throw new Error(JSON.stringify(out));
for (let k = 0; k < 3; k++) { dlg().querySelector('#next-button').click(); await w(1500); }
const ex = dlg().querySelector('#second-container-expand-button');
if (ex) { ex.scrollIntoView(); ex.click(); await w(1000); }
const dp = dlg().querySelector('#datepicker-trigger');
if (!dp) throw new Error('no schedule date field');
dp.scrollIntoView({block: 'center'}); await w(500);
return out;
})()""" % (json.dumps(T), json.dumps(D))

OPEN_DATE = (r"document.querySelector('ytcp-uploads-dialog #datepicker-trigger').click(); await new Promise(r=>setTimeout(r,900)); "
             r"const i=[...document.querySelectorAll('input')].find(x=>/^[A-Z][a-z]{2} \d{1,2}, \d{4}$/.test(x.value) && x.offsetParent); "
             r"if(!i) throw new Error('no date input'); i.focus(); i.select(); i.value")
OPEN_TIME = (r"const t=[...document.querySelectorAll('ytcp-uploads-dialog input')].find(x=>/\d:\d\d\s*[AP]M/.test(x.value) && x.offsetParent); "
             r"if(!t) throw new Error('no time input'); t.focus(); t.select(); t.value")
SCHEDULE = (r"await (async () => { const d=document.querySelector('ytcp-uploads-dialog'); const dt=d.querySelector('#datepicker-trigger').innerText.trim(); "
            r"const tm=([...d.querySelectorAll('input')].map(i=>i.value).find(v=>/\d:\d\d\s*[AP]M/.test(v))||'').replace(/\s/g,' '); "
            r"if(dt!==%s||tm!==%s) throw new Error('date/time wrong: '+dt+' '+tm); "
            r"const b=d.querySelector('#done-button'); if(!b || !/^Schedule$/.test(b.innerText.trim())) throw new Error('no Schedule button'); "
            r"b.click(); await new Promise(r=>setTimeout(r,5000)); return {dt,tm}; })()") % (json.dumps(day), json.dumps(tm))
RESULT = (r"({t:[...document.querySelectorAll('ytcp-video-share-dialog, ytcp-uploads-still-processing-dialog')].map(x=>x.innerText).join(' ').replace(/\s+/g,' ').slice(0,160), "
          r"links:[...new Set((document.body.innerHTML.match(/youtube\.com\/shorts\/[A-Za-z0-9_-]{11}/g)||[]))]})")


def c(action, **k):
    d = {"action": action, "tabId": TAB}
    d.update(k)
    return {"name": "computer", "input": d}


def js(t):
    return {"name": "javascript_tool", "input": {"action": "javascript_exec", "tabId": TAB, "text": t}}


acts = [
    {"name": "navigate", "input": {"url": URL, "tabId": TAB}},
    c("wait", duration=2),
    {"name": "find", "input": {"query": "file input for selecting video files in Upload videos dialog", "tabId": TAB}},
    {"name": "file_upload", "input": {"paths": [str(post / f"packet-path-sd{n}.mp4")], "ref": "ref_201", "tabId": TAB}},
    js(FILL),
    js(OPEN_DATE),
    c("type", text=day, action_summary="Types the schedule date " + day),
    c("key", text="Return", action_summary="Confirms the schedule date"), c("wait", duration=1),
    js(OPEN_TIME),
    c("type", text=tm, action_summary="Types the time " + tm),
    c("key", text="Return", action_summary="Confirms the time"), c("wait", duration=1),
    js(SCHEDULE),
    js(RESULT),
]
print(json.dumps(acts, ensure_ascii=False))
