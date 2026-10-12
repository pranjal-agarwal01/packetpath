# Instagram writing checks (vendored)

Three scripts copied from Jake Schincariol's instagram-agent-skill (MIT, see LICENSE), so Packet Path
doesn't need the Instaauto project's `.claude/skills` to run its quality gates.

```
python tools/ig/hookscore.py --hook "one line"             # hook score; keep 70+
python tools/ig/caption.py posts/sdNN/caption.txt --keywords "a,b,c"   # want VERDICT READY
python tools/ig/detect.py posts/sdNN/caption.txt           # human-tone score; want PASS (about 70+)
```

Set `PYTHONIOENCODING=utf-8` on Windows so the bar charts print.
