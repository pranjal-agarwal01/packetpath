# Packet Path schedule

Every episode, when it goes out and where. Episodes 01-06 went out at 7:00 PM IST; from Fri 23 Oct 2026 there are two
a day, at 9:00 AM and 7:00 PM IST (user, 2026-10-22). Claude updates this after each run. Details per episode are in
`posts/sdNN/POSTED.md`.

**Last scheduled day: Instagram Wed 16 Dec 2026 (7:00 PM), Episode 82. YouTube: Wed 16 Dec 2026, 7:00 PM, Episode 82 (catch-ups of 47-62 run to Fri 18 Dec, 4:00 PM).** The run on 2026-12-09/10 made Episodes 69-82 (local Ryan voice, 80-90 word scripts, 35-42 s films) for Thu 10 Dec to Wed 16 Dec, 9:00 AM and 7:00 PM IST, and scheduled all 14 reels on Instagram (14 slots checked in Content → Scheduled on 10 Dec) and Shorts 69-78 on YouTube (checked in Content → Shorts). No carousels this batch: the 28 Nov pause covered the next batch, and that batch is this one. Nothing went out between Sun 29 Nov and Wed 9 Dec: the 22 slots in between were skipped, so every later target in TOPICS.md moved 11 days. Still to do:

- **YouTube 79-82 and the 47-68 backlog** (user, 2026-12-10: upload the backlog too). The unverified channel takes 10 uploads
  per 24 hours, so they go up over three nights with `tools/yt_upload_batch.py` (`--catchup` drops the stale "Part N drops ..."
  line). Catch-ups go out at 1:00 PM and 4:00 PM IST, between the regular slots, like 17-18 and 37-40 did:
  - Fri 11 Dec, done 01:07-01:35: 79-82 in their own slots (15-16 Dec, 9 AM / 7 PM), then 47-52 (11-13 Dec), all checked in
    Content → Shorts (52 was still processing to HD; its dialog said Sun 13 Dec, 4:00 PM).
  - Sat 12 Dec, done 01:28-01:39: 53-62 (14-18 Dec), all checked in Content → Shorts; 52 also shows Scheduled now.
  - Sun 13 Dec, from about 1:47 AM: 63-68 (19-21 Dec).
  Catch-up N goes out on 11 Dec + (N-47) // 2 days, at 1:00 PM for odd N and 4:00 PM for even N.
- **Carousels:** compare reel reach for 10-16 Dec with 15-27 Nov, then ask the user whether carousels come back.

**Carousels (Instagram only, 1:00 PM and 10:00 PM IST; user, 2026-11-05):** each is the twin of a reel that has
already gone out, in the second carousel slot after it: a 9 AM reel's at 10 PM the same day, a 7 PM reel's at 1 PM
the next day (CLAUDE.md, "Carousels"). Episode 28's was the trial; the carousels of 27 and 29-40
were backfilled the same day, so every reel of 6-12 Nov has one (checked in Content → Scheduled).

| Carousel of | Goes live (IST) | Instagram (@packetpath1210) | Status |
|---|---|---|---|
| 27: Quiz: TCP or UDP? Five apps, you pick | Fri 6 Nov 2026, 10:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 28: Functional vs non-functional requirements | Sat 7 Nov 2026, 1:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 29: What's inside an HTTP request and response | Sat 7 Nov 2026, 10:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 30: GET vs POST, and why GET should never change data | Sun 8 Nov 2026, 1:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 31: Design a unique ID generator (Snowflake-style IDs) | Sun 8 Nov 2026, 10:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 32: How an email reaches an inbox | Mon 9 Nov 2026, 1:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 33: Retry storm: when every client tries again at once | Mon 9 Nov 2026, 10:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 34: Quiz: what do 200, 301, 404, 429 and 503 mean? | Tue 10 Nov 2026, 1:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 35: Back-of-envelope estimation: the method | Tue 10 Nov 2026, 10:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 36: The TLS handshake: how two strangers agree on a secret | Wed 11 Nov 2026, 1:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 37: Forward proxy vs reverse proxy | Wed 11 Nov 2026, 10:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 38: Design a leaderboard | Thu 12 Nov 2026, 1:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 39: How spam filters decide: SPF, DKIM and DMARC | Thu 12 Nov 2026, 10:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 40: AWS S3 down for hours: one wrong input (Feb 28, 2017) | Fri 13 Nov 2026, 1:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 41: Recap: the first month in 60 seconds | Sun 15 Nov 2026, 10:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 42: Latency numbers every engineer should know | Mon 16 Nov 2026, 1:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 43: Cookies and sessions: how a site remembers you | Mon 16 Nov 2026, 10:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 44: Authentication vs authorization | Tue 17 Nov 2026, 1:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 45: Design a notification system, part 1: one API, many channels | Tue 17 Nov 2026, 10:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 46: How a card payment at a shop gets approved | Wed 18 Nov 2026, 1:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 47: Pattern: Thundering herd | Wed 18 Nov 2026, 10:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 48: Quiz: SQL or NoSQL? Five apps, you pick | Thu 19 Nov 2026, 1:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 49: Powers of two and storage units, fast | Thu 19 Nov 2026, 10:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 50: NAT: how your whole home shares one IP address | Fri 20 Nov 2026, 1:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 51: Sessions vs JWTs | Fri 20 Nov 2026, 10:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 52: Design a notification system, part 2: retries, dedupe, preferences | Sat 21 Nov 2026, 1:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 53: How an OTP SMS reaches your phone | Sat 21 Nov 2026, 10:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 54: Outage: Cloudflare's regex takes down the WAF (Jul 2, 2019) | Sun 22 Nov 2026, 1:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 55: Quiz: spot the single point of failure | Sun 22 Nov 2026, 10:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 56: Design the API first | Mon 23 Nov 2026, 1:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 57: WebSockets: keeping a live line open | Mon 23 Nov 2026, 10:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 58: Hashing vs encryption | Tue 24 Nov 2026, 1:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 59: Design autocomplete, part 1: the trie | Tue 24 Nov 2026, 10:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 60: How FASTag pays a toll | Wed 25 Nov 2026, 1:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 61: Pattern: Cache stampede | Wed 25 Nov 2026, 10:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 62: Estimate: storage for 1 million photos | Thu 26 Nov 2026, 1:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 63: Sketch the data model | Thu 26 Nov 2026, 10:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 64: Webhooks: don't call us, we'll call you | Fri 27 Nov 2026, 1:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 65: Symmetric vs asymmetric encryption | Fri 27 Nov 2026, 10:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 66: Design autocomplete, part 2: keeping suggestions fresh and fast | Sat 28 Nov 2026, 1:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 67: How Aadhaar OTP verification works | Sat 28 Nov 2026, 10:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |
| 68: Outage: GitLab deletes a production database (Jan 31, 2017) | Sun 29 Nov 2026, 1:00 PM | Scheduled (Business Suite, Photo post, 8 slides) | Scheduled |

| # | Topic | Goes live (IST) | Instagram (@packetpath1210) | YouTube Short | Status |
|---|---|---|---|---|---|
| 01 | What happens when you type google.com | Mon 12 Oct 2026 | [reel](https://www.instagram.com/packetpath1210/reel/DeZHzwbKYJF/) | [lf9C-eeo0Lo](https://youtube.com/shorts/lf9C-eeo0Lo) | Live |
| 02 | How a load balancer works | Tue 13 Oct 2026 | Scheduled (Business Suite) | [uIdwWJkFBkI](https://youtube.com/shorts/uIdwWJkFBkI) | YouTube live; Instagram not re-checked |
| 03 | Caching: why the second request is faster | Wed 14 Oct 2026 | Scheduled (Business Suite) | [AWjYxDEhrG0](https://youtube.com/shorts/AWjYxDEhrG0) | YouTube live; Instagram not re-checked |
| 04 | How a CDN gets a video to you | Thu 15 Oct 2026 | Scheduled (Business Suite) | [5NAecgdzdV4](https://youtube.com/shorts/5NAecgdzdV4) | YouTube live; Instagram not re-checked |
| 05 | SQL vs NoSQL | Fri 16 Oct 2026 | Scheduled (Business Suite) | [5OaaRAhSVS0](https://youtube.com/shorts/5OaaRAhSVS0) | YouTube live; Instagram not re-checked |
| 06 | Rate limiting: the token bucket | Sat 17 Oct 2026 | Scheduled (Business Suite) | [Z07XATOjuTI](https://youtube.com/shorts/Z07XATOjuTI) | YouTube live; Instagram not re-checked |
| 07 | Sharding vs replication | Fri 23 Oct 2026, 9:00 AM | Scheduled (Business Suite) | [oBHT8ffb_p0](https://youtube.com/shorts/oBHT8ffb_p0) | Scheduled |
| 08 | Message queues: why apps don't wait | Fri 23 Oct 2026, 7:00 PM | Scheduled (Business Suite) | [OmahSnkdZys](https://youtube.com/shorts/OmahSnkdZys) | Scheduled |
| 09 | Consistent hashing | Sat 24 Oct 2026, 9:00 AM | Scheduled (Business Suite) | [LjxMIA-YN8I](https://youtube.com/shorts/LjxMIA-YN8I) | Scheduled |
| 10 | How WhatsApp delivers a message | Sat 24 Oct 2026, 7:00 PM | Scheduled (Business Suite) | [VS36VWecdBQ](https://youtube.com/shorts/VS36VWecdBQ) | Scheduled |
| 11 | Design a URL shortener | Sun 25 Oct 2026, 9:00 AM | Scheduled (Business Suite) | [v89ggZGRSDc](https://youtube.com/shorts/v89ggZGRSDc) | Scheduled |
| 12 | How a UPI payment moves money | Sun 25 Oct 2026, 7:00 PM | Scheduled (Business Suite) | [EvsoEpDJ814](https://youtube.com/shorts/EvsoEpDJ814) | Scheduled |
| 13 | Quiz: the 5 steps of loading a web page | Mon 26 Oct 2026, 9:00 AM | Scheduled (Business Suite) | [-XiKrczTLmI](https://youtube.com/shorts/-XiKrczTLmI) | Scheduled |
| 14 | How to structure a 45-minute system design interview | Mon 26 Oct 2026, 7:00 PM | Scheduled (Business Suite) | [vD1kLbJdAh8](https://youtube.com/shorts/vD1kLbJdAh8) | Scheduled |
| 15 | How DNS finds an address | Tue 27 Oct 2026, 9:00 AM | Posted Tue 27 Oct, 9:01 AM (Business Suite; link not recorded) | [gcqi2GOYWBs](https://youtube.com/shorts/gcqi2GOYWBs) | Live |
| 16 | TCP vs UDP | Tue 27 Oct 2026, 7:00 PM | Posted Tue 27 Oct, 7:01 PM (Business Suite; link not recorded) | [5kxbZKlTQQc](https://youtube.com/shorts/5kxbZKlTQQc) | Live |
| 17 | Design a rate limiter, part 1 | Wed 28 Oct 2026, 9:00 AM | Posted Wed 28 Oct, 9:01 AM (Business Suite; link not recorded) | [SshYVj14Wmg](https://youtube.com/shorts/SshYVj14Wmg), Sat 31 Oct, 1:00 PM (catch-up) | Instagram live; YouTube scheduled |
| 18 | How Netflix gets a show to your TV | Wed 28 Oct 2026, 7:00 PM | Posted Wed 28 Oct, 7:00 PM (Business Suite; link not recorded) | [0S0mEnp1QF0](https://youtube.com/shorts/0S0mEnp1QF0), Sat 31 Oct, 4:00 PM (catch-up) | Instagram live; YouTube scheduled |
| 19 | Cascading failure: one slow service takes down the rest | Thu 29 Oct 2026, 9:00 AM | Posted Thu 29 Oct, 9:01 AM (Business Suite; link not recorded) | [W3cwcJ9zEQ4](https://youtube.com/shorts/W3cwcJ9zEQ4), Sun 1 Nov, 1:00 PM (catch-up) | Instagram live; YouTube scheduled |
| 20 | Quiz: browser cache, CDN or server? | Thu 29 Oct 2026, 7:00 PM | Posted Thu 29 Oct, 7:01 PM (Business Suite; link not recorded) | [0rVZZyDhMBQ](https://youtube.com/shorts/0rVZZyDhMBQ), Sun 1 Nov, 4:00 PM (catch-up) | Instagram live; YouTube scheduled |
| 21 | The 5 questions to ask before you design anything | Sat 31 Oct 2026, 9:00 AM | Scheduled (Business Suite) | [Thyasb7O7VU](https://youtube.com/shorts/Thyasb7O7VU) | Scheduled |
| 22 | IP addresses and ports: how data finds the right app | Sat 31 Oct 2026, 7:00 PM | Scheduled (Business Suite) | [cuxsTXwcsBA](https://youtube.com/shorts/cuxsTXwcsBA) | Scheduled |
| 23 | HTTP/1.1 vs HTTP/2 vs HTTP/3 | Sun 1 Nov 2026, 9:00 AM | Scheduled (Business Suite) | [NUIHbM4hSMY](https://youtube.com/shorts/NUIHbM4hSMY) | Scheduled |
| 24 | Design a rate limiter, part 2 | Sun 1 Nov 2026, 7:00 PM | Scheduled (Business Suite) | [k_2J0pAc5E4](https://youtube.com/shorts/k_2J0pAc5E4) | Scheduled |
| 25 | How Google Search finds a page: crawl, index, rank | Mon 2 Nov 2026, 9:00 AM | Scheduled (Business Suite) | [xJ-YIqcoP6M](https://youtube.com/shorts/xJ-YIqcoP6M) | Scheduled |
| 26 | Facebook, Instagram and WhatsApp go dark (Oct 4, 2021) | Mon 2 Nov 2026, 7:00 PM | Scheduled (Business Suite) | [Q5QkmZnW33Q](https://youtube.com/shorts/Q5QkmZnW33Q) | Scheduled |
| 27 | Quiz: TCP or UDP? Five apps, you pick | Fri 6 Nov 2026, 9:00 AM | Scheduled (Business Suite) | [mHKDFgaGUds](https://youtube.com/shorts/mHKDFgaGUds) | Scheduled |
| 28 | Functional vs non-functional requirements | Fri 6 Nov 2026, 7:00 PM | Scheduled (Business Suite) | [tpIicJ5KPi8](https://youtube.com/shorts/tpIicJ5KPi8) | Scheduled |
| 29 | What's inside an HTTP request and response | Sat 7 Nov 2026, 9:00 AM | Scheduled (Business Suite) | [o65ljl1FRB8](https://youtube.com/shorts/o65ljl1FRB8) | Scheduled |
| 30 | GET vs POST, and why GET should never change data | Sat 7 Nov 2026, 7:00 PM | Scheduled (Business Suite) | [O0Fx4Qf0J-s](https://youtube.com/shorts/O0Fx4Qf0J-s) | Scheduled |
| 31 | Design a unique ID generator (Snowflake-style IDs) | Sun 8 Nov 2026, 9:00 AM | Scheduled (Business Suite) | [998hWIXRsPI](https://youtube.com/shorts/998hWIXRsPI) | Scheduled |
| 32 | How an email reaches an inbox | Sun 8 Nov 2026, 7:00 PM | Scheduled (Business Suite) | [G2iFm-v4EIg](https://youtube.com/shorts/G2iFm-v4EIg) | Scheduled |
| 33 | Retry storm: when every client tries again at once | Mon 9 Nov 2026, 9:00 AM | Scheduled (Business Suite) | [kS8lbI8-meI](https://youtube.com/shorts/kS8lbI8-meI) | Scheduled |
| 34 | Quiz: what do 200, 301, 404, 429 and 503 mean? | Mon 9 Nov 2026, 7:00 PM | Scheduled (Business Suite) | [Lnhz-qIKOiU](https://youtube.com/shorts/Lnhz-qIKOiU) | Scheduled |
| 35 | Back-of-envelope estimation: the method | Tue 10 Nov 2026, 9:00 AM | Scheduled (Business Suite) | [qsoSg64uhmI](https://youtube.com/shorts/qsoSg64uhmI) | Scheduled |
| 36 | The TLS handshake: how two strangers agree on a secret | Tue 10 Nov 2026, 7:00 PM | Scheduled (Business Suite) | [ApJ4MRxCP4c](https://youtube.com/shorts/ApJ4MRxCP4c) | Scheduled |
| 37 | Forward proxy vs reverse proxy | Wed 11 Nov 2026, 9:00 AM | Scheduled (Business Suite) | [HS7GTXZFAqM](https://youtube.com/shorts/HS7GTXZFAqM), Sun 15 Nov, 1:00 PM (catch-up) | Scheduled |
| 38 | Design a leaderboard | Wed 11 Nov 2026, 7:00 PM | Scheduled (Business Suite) | [YItpaeoNgFk](https://youtube.com/shorts/YItpaeoNgFk), Sun 15 Nov, 4:00 PM (catch-up) | Scheduled |
| 39 | How spam filters decide: SPF, DKIM and DMARC | Thu 12 Nov 2026, 9:00 AM | Scheduled (Business Suite) | [dYUwTfo9A_4](https://youtube.com/shorts/dYUwTfo9A_4), Mon 16 Nov, 1:00 PM (catch-up) | Scheduled |
| 40 | AWS S3 down for hours: one wrong input (Feb 28, 2017) | Thu 12 Nov 2026, 7:00 PM | Scheduled (Business Suite) | [RtSBEAH23Lg](https://youtube.com/shorts/RtSBEAH23Lg), Mon 16 Nov, 4:00 PM (catch-up) | Scheduled |
| 41 | Recap: the first month in 60 seconds | Sun 15 Nov 2026, 9:00 AM | Posted Sun 15 Nov, 9:00 AM (Business Suite; link not recorded) | [ar7SJJ8-8sQ](https://youtube.com/shorts/ar7SJJ8-8sQ) | Instagram live; YouTube scheduled |
| 42 | Latency numbers every engineer should know | Sun 15 Nov 2026, 7:00 PM | Scheduled (Business Suite) | [jXUKmYhGRL8](https://youtube.com/shorts/jXUKmYhGRL8) | Scheduled |
| 43 | Cookies and sessions: how a site remembers you | Mon 16 Nov 2026, 9:00 AM | Scheduled (Business Suite) | [Hz6Tfb7t-f8](https://youtube.com/shorts/Hz6Tfb7t-f8) | Scheduled |
| 44 | Authentication vs authorization | Mon 16 Nov 2026, 7:00 PM | Scheduled (Business Suite) | [F4W4iJVWGgg](https://youtube.com/shorts/F4W4iJVWGgg) | Scheduled |
| 45 | Design a notification system, part 1: one API, many channels | Tue 17 Nov 2026, 9:00 AM | Scheduled (Business Suite) | [2en1sL8BseI](https://youtube.com/shorts/2en1sL8BseI) | Scheduled |
| 46 | How a card payment at a shop gets approved | Tue 17 Nov 2026, 7:00 PM | Scheduled (Business Suite) | [z6FSIDer_x8](https://youtube.com/shorts/z6FSIDer_x8) | Scheduled |
| 47 | Pattern: Thundering herd | Wed 18 Nov 2026, 9:00 AM | Scheduled (Business Suite) | [sCoPrg0ZHxo](https://youtube.com/shorts/sCoPrg0ZHxo), Fri 11 Dec, 1:00 PM (catch-up) | Instagram scheduled; YouTube scheduled |
| 48 | Quiz: SQL or NoSQL? Five apps, you pick | Wed 18 Nov 2026, 7:00 PM | Scheduled (Business Suite) | [M0v2pQ0Gui8](https://youtube.com/shorts/M0v2pQ0Gui8), Fri 11 Dec, 4:00 PM (catch-up) | Instagram scheduled; YouTube scheduled |
| 49 | Powers of two and storage units, fast | Thu 19 Nov 2026, 9:00 AM | Scheduled (Business Suite) | [tOfLJgPVboU](https://youtube.com/shorts/tOfLJgPVboU), Sat 12 Dec, 1:00 PM (catch-up) | Instagram scheduled; YouTube scheduled |
| 50 | NAT: how your whole home shares one IP address | Thu 19 Nov 2026, 7:00 PM | Scheduled (Business Suite) | [XVVUXYBp0ks](https://youtube.com/shorts/XVVUXYBp0ks), Sat 12 Dec, 4:00 PM (catch-up) | Instagram scheduled; YouTube scheduled |
| 51 | Sessions vs JWTs | Fri 20 Nov 2026, 9:00 AM | Scheduled (Business Suite) | [BBaQ1upZTwI](https://youtube.com/shorts/BBaQ1upZTwI), Sun 13 Dec, 1:00 PM (catch-up) | Instagram scheduled; YouTube scheduled |
| 52 | Design a notification system, part 2: retries, dedupe, preferences | Fri 20 Nov 2026, 7:00 PM | Scheduled (Business Suite) | [XeZyCCzbyz4](https://youtube.com/shorts/XeZyCCzbyz4), Sun 13 Dec, 4:00 PM (catch-up) | Instagram scheduled; YouTube scheduled |
| 53 | How an OTP SMS reaches your phone | Sat 21 Nov 2026, 9:00 AM | Scheduled (Business Suite) | [URIqaPSLsII](https://youtube.com/shorts/URIqaPSLsII), Mon 14 Dec, 1:00 PM (catch-up) | Instagram scheduled; YouTube scheduled |
| 54 | Outage: Cloudflare's regex takes down the WAF (Jul 2, 2019) | Sat 21 Nov 2026, 7:00 PM | Scheduled (Business Suite) | [8iOYfXPttto](https://youtube.com/shorts/8iOYfXPttto), Mon 14 Dec, 4:00 PM (catch-up) | Instagram scheduled; YouTube scheduled |
| 55 | Quiz: spot the single point of failure | Sun 22 Nov 2026, 9:00 AM | Scheduled (Business Suite) | [-hY48AWfT8c](https://youtube.com/shorts/-hY48AWfT8c), Tue 15 Dec, 1:00 PM (catch-up) | Instagram scheduled; YouTube scheduled |
| 56 | Design the API first | Sun 22 Nov 2026, 7:00 PM | Scheduled (Business Suite) | [zMmuKZ4muW4](https://youtube.com/shorts/zMmuKZ4muW4), Tue 15 Dec, 4:00 PM (catch-up) | Instagram scheduled; YouTube scheduled |
| 57 | WebSockets: keeping a live line open | Mon 23 Nov 2026, 9:00 AM | Scheduled (Business Suite) | [VWqZok_fhAs](https://youtube.com/shorts/VWqZok_fhAs), Wed 16 Dec, 1:00 PM (catch-up) | Instagram scheduled; YouTube scheduled |
| 58 | Hashing vs encryption | Mon 23 Nov 2026, 7:00 PM | Scheduled (Business Suite) | [U4nrwLAv68k](https://youtube.com/shorts/U4nrwLAv68k), Wed 16 Dec, 4:00 PM (catch-up) | Instagram scheduled; YouTube scheduled |
| 59 | Design autocomplete, part 1: the trie | Tue 24 Nov 2026, 9:00 AM | Scheduled (Business Suite) | [vRdVK1iH_1M](https://youtube.com/shorts/vRdVK1iH_1M), Thu 17 Dec, 1:00 PM (catch-up) | Instagram scheduled; YouTube scheduled |
| 60 | How FASTag pays a toll | Tue 24 Nov 2026, 7:00 PM | Scheduled (Business Suite) | [AgaNEig86Zg](https://youtube.com/shorts/AgaNEig86Zg), Thu 17 Dec, 4:00 PM (catch-up) | Instagram scheduled; YouTube scheduled |
| 61 | Pattern: Cache stampede | Wed 25 Nov 2026, 9:00 AM | Scheduled (Business Suite) | [6syBORXkJpU](https://youtube.com/shorts/6syBORXkJpU), Fri 18 Dec, 1:00 PM (catch-up) | Instagram scheduled; YouTube scheduled |
| 62 | Estimate: storage for 1 million photos | Wed 25 Nov 2026, 7:00 PM | Scheduled (Business Suite) | [iVuscfJY9T0](https://youtube.com/shorts/iVuscfJY9T0), Fri 18 Dec, 4:00 PM (catch-up) | Instagram scheduled; YouTube scheduled |
| 63 | Sketch the data model | Thu 26 Nov 2026, 9:00 AM | Scheduled (Business Suite) | Not uploaded yet (daily limit) | Instagram scheduled; YouTube waiting |
| 64 | Webhooks: don't call us, we'll call you | Thu 26 Nov 2026, 7:00 PM | Scheduled (Business Suite) | Not uploaded yet (daily limit) | Instagram scheduled; YouTube waiting |
| 65 | Symmetric vs asymmetric encryption | Fri 27 Nov 2026, 9:00 AM | Scheduled (Business Suite) | Not uploaded yet (daily limit) | Instagram scheduled; YouTube waiting |
| 66 | Design autocomplete, part 2: keeping suggestions fresh and fast | Fri 27 Nov 2026, 7:00 PM | Scheduled (Business Suite) | Not uploaded yet (daily limit) | Instagram scheduled; YouTube waiting |
| 67 | How Aadhaar OTP verification works | Sat 28 Nov 2026, 9:00 AM | Scheduled (Business Suite) | Not uploaded yet (daily limit) | Instagram scheduled; YouTube waiting |
| 68 | Outage: GitLab deletes a production database (Jan 31, 2017) | Sat 28 Nov 2026, 7:00 PM | Scheduled (Business Suite) | Not uploaded yet (daily limit) | Instagram scheduled; YouTube waiting |
| 69 | What happens when you tap "Sign in with Google" | Thu 10 Dec 2026, 9:00 AM | Scheduled (Business Suite) | [FjWSSZKvqFk](https://youtube.com/shorts/FjWSSZKvqFk) | Scheduled |
| 70 | Monolith vs microservices | Thu 10 Dec 2026, 7:00 PM | Scheduled (Business Suite) | [y-zKj4Z3lyU](https://youtube.com/shorts/y-zKj4Z3lyU) | Scheduled |
| 71 | Design a news feed, part 1: posting and storing | Fri 11 Dec 2026, 9:00 AM | Scheduled (Business Suite) | [tg39S6vF6Eo](https://youtube.com/shorts/tg39S6vF6Eo) | Scheduled |
| 72 | Database indexes: skipping the full table scan | Fri 11 Dec 2026, 7:00 PM | Scheduled (Business Suite) | [xnZ5eMXixc8](https://youtube.com/shorts/xnZ5eMXixc8) | Scheduled |
| 73 | What happens when you click "Forgot password" | Sat 12 Dec 2026, 9:00 AM | Scheduled (Business Suite) | [lbaSx_Ydv6c](https://youtube.com/shorts/lbaSx_Ydv6c) | Scheduled |
| 74 | Polling vs long polling vs WebSockets vs SSE | Sat 12 Dec 2026, 7:00 PM | Scheduled (Business Suite) | [cP1XYqRmQGc](https://youtube.com/shorts/cP1XYqRmQGc) | Scheduled |
| 75 | Interview skills: draw the high-level diagram | Sun 13 Dec 2026, 9:00 AM | Scheduled (Business Suite) | [QhrCSeDqaZE](https://youtube.com/shorts/QhrCSeDqaZE) | Scheduled |
| 76 | Design a news feed, part 2: building the feed | Sun 13 Dec 2026, 7:00 PM | Scheduled (Business Suite) | [F5GbQHxWjt4](https://youtube.com/shorts/F5GbQHxWjt4) | Scheduled |
| 77 | What happens when you join a video call: WebRTC, STUN, TURN | Mon 14 Dec 2026, 9:00 AM | Scheduled (Business Suite) | [AoWwsbFH77Q](https://youtube.com/shorts/AoWwsbFH77Q) | Scheduled |
| 78 | REST vs GraphQL | Mon 14 Dec 2026, 7:00 PM | Scheduled (Business Suite) | [mVsNKq52GAk](https://youtube.com/shorts/mVsNKq52GAk) | Scheduled |
| 79 | Interview skills: find the bottleneck | Tue 15 Dec 2026, 9:00 AM | Scheduled (Business Suite) | [PEeTQD8QOsQ](https://youtube.com/shorts/PEeTQD8QOsQ) | Instagram scheduled; YouTube scheduled |
| 80 | Transactions and ACID | Tue 15 Dec 2026, 7:00 PM | Scheduled (Business Suite) | [kJoSrSaKyvQ](https://youtube.com/shorts/kJoSrSaKyvQ) | Instagram scheduled; YouTube scheduled |
| 81 | What happens when you git push | Wed 16 Dec 2026, 9:00 AM | Scheduled (Business Suite) | [-XEBxgThXfk](https://youtube.com/shorts/-XEBxgThXfk) | Instagram scheduled; YouTube scheduled |
| 82 | Vertical vs horizontal scaling | Wed 16 Dec 2026, 7:00 PM | Scheduled (Business Suite) | [6Hn1qv7CDg8](https://youtube.com/shorts/6Hn1qv7CDg8) | Instagram scheduled; YouTube scheduled |
