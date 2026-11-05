# Packet Path topic bank

The first 300 episodes, in posting order. Episodes 001-006 went out one a day at 7 PM (12-17 Oct
2026). From Fri 23 Oct 2026 it's two reels a day, at 9 AM and 7 PM IST (user, 2026-10-22), so
episode 007 is the 9 AM post on 23 Oct and episode 300 lands on Mon 22 Mar 2027, 7 PM (both 30 Oct 2026 slots were skipped, so
episodes 021 onward moved one day on 2026-10-30; the six 3-5 Nov 2026 slots were skipped too, so
episodes 027 onward moved three more days on 2026-11-05). The dates are
targets: if a slot is skipped, everything after it moves by one slot.

## How to use this list

- Take the next unposted episode, make it, post it, then tick it here (✅) and add its links to
  `posts/sdNN/POSTED.md`.
- Move topics around freely. If something is in the news (a big outage, a launch), it can jump
  the queue.
- Every claim must hold up. This channel teaches engineers, and they will check.
  - "Real app" episodes say "simplified" and use only public information. The last column says
    where to check.
  - "When it fails" outage episodes come only from the company's public postmortem or an
    official report. The last column names it.
  - If a number isn't confirmed, write `{{number}}` in the script and find it before recording.
- Estimates (Saturday) show their assumptions on screen, so the maths can be checked.
- AI topics stay on the infrastructure side (how the servers work). AI concepts belong to the
  "Tech, as a Recipe" series.

## The weekly rotation

The look and format stay the same every day. Only the type of episode changes.
With two posts a day, the Type column keeps this rotation's order, but a type no longer
falls on its weekday.

| Day | Type | What it is |
|---|---|---|
| Mon | Concept | One building block, easiest first |
| Tue | This vs that | Two or three options side by side, and when to pick each |
| Wed | Design | A classic interview design, in parts. The close says "follow for part N" |
| Thu | Real app | How a real product works, simplified, from public sources |
| Fri | When it fails | A failure pattern one week, a famous outage the next |
| Sat | Quiz / recap | Reuses earlier visuals, so it's the cheapest day to make |
| Sun | Interview skills | How to use all of this in the room |

Mondays go from networking to storage to caching to reliability to messaging to distributed
systems, so each concept builds on the ones before.

## Already planned: episodes 1-12

| # | Target date | Type | Topic | Check facts against |
|---|---|---|---|---|
| 001 ✅ | Mon 12 Oct 2026 | Concept | What happens when you type google.com | Posted 2026-10-12 |
| 002 | Tue 13 Oct 2026 | Concept | How a load balancer works |  |
| 003 | Wed 14 Oct 2026 | Concept | Caching: why the second load is faster |  |
| 004 | Thu 15 Oct 2026 | Concept | How a CDN gets a video to you |  |
| 005 | Fri 16 Oct 2026 | This vs that | SQL vs NoSQL |  |
| 006 | Sat 17 Oct 2026 | Concept | Rate limiting: the token bucket |  |
| 007 | Fri 23 Oct 2026, 9 AM | This vs that | Sharding vs replication | Made 2026-10-22 (posts/sd07); scheduled on Instagram and YouTube |
| 008 | Fri 23 Oct 2026, 7 PM | Concept | Message queues: why apps don't wait | Made 2026-10-22 (posts/sd08); scheduled on Instagram and YouTube |
| 009 | Sat 24 Oct 2026, 9 AM | Concept | Consistent hashing | Made 2026-10-22 (posts/sd09); scheduled on Instagram and YouTube |
| 010 | Sat 24 Oct 2026, 7 PM | Real app | How WhatsApp delivers a message | WhatsApp's public engineering talks; keep it high level; Made 2026-10-22 (posts/sd10); scheduled on Instagram and YouTube |
| 011 | Sun 25 Oct 2026, 9 AM | Design | Design a URL shortener | Made 2026-10-22 (posts/sd11); scheduled on Instagram and YouTube |
| 012 | Sun 25 Oct 2026, 7 PM | Real app | How a UPI payment moves money | NPCI's public UPI documentation; Made 2026-10-22 (posts/sd12); scheduled on Instagram and YouTube |

## The first weekend: episodes 13-14

| # | Target date | Type | Topic | Check facts against |
|---|---|---|---|---|
| 013 | Mon 26 Oct 2026, 9 AM | Quiz / recap | Quiz: put the 7 steps of loading a page in order | Made 2026-10-22 (posts/sd13); scheduled on Instagram and YouTube; made as 5 steps (DNS, TCP, TLS, HTTP, render) |
| 014 | Mon 26 Oct 2026, 7 PM | Interview skills | How to structure a 45-minute system design interview | Made 2026-10-22 (posts/sd14); scheduled on Instagram and YouTube |

## Weeks 1-6: episodes 15-56

| # | Target date | Type | Topic | Check facts against |
|---|---|---|---|---|
| 015 | Tue 27 Oct 2026, 9 AM | Concept | How DNS finds an address: resolver, root, TLD, authoritative | Made 2026-10-22 (posts/sd15); scheduled on Instagram and YouTube |
| 016 | Tue 27 Oct 2026, 7 PM | This vs that | TCP vs UDP | Made 2026-10-22 (posts/sd16); scheduled on Instagram and YouTube |
| 017 | Wed 28 Oct 2026, 9 AM | Design | Design a rate limiter, part 1: where it sits and what it counts | Made 2026-10-22 (posts/sd17); Instagram posted 28 Oct; YouTube scheduled 31 Oct (catch-up) |
| 018 | Wed 28 Oct 2026, 7 PM | Real app | How Netflix gets a show to your TV | Netflix Open Connect (openconnect.netflix.com); Made 2026-10-22 (posts/sd18); Instagram posted 28 Oct; YouTube scheduled 31 Oct (catch-up) |
| 019 | Thu 29 Oct 2026, 9 AM | When it fails | Pattern: Cascading failure: one slow service takes down the rest | Made 2026-10-22 (posts/sd19); Instagram posted 29 Oct; YouTube scheduled 1 Nov (catch-up) |
| 020 | Thu 29 Oct 2026, 7 PM | Quiz / recap | Quiz: browser cache, CDN or server, who answers first? | Made 2026-10-22 (posts/sd20); Instagram posted 29 Oct; YouTube scheduled 1 Nov (catch-up) |
| 021 | Sat 31 Oct 2026, 9 AM | Interview skills | The clarifying questions to ask in the first 5 minutes | Made 2026-10-30 (posts/sd21); scheduled on Instagram and YouTube |
| 022 | Sat 31 Oct 2026, 7 PM | Concept | IP addresses and ports: how data finds the right app | Made 2026-10-30 (posts/sd22); scheduled on Instagram and YouTube |
| 023 | Sun 1 Nov 2026, 9 AM | This vs that | HTTP/1.1 vs HTTP/2 vs HTTP/3 | Made 2026-10-30 (posts/sd23); scheduled on Instagram and YouTube |
| 024 | Sun 1 Nov 2026, 7 PM | Design | Design a rate limiter, part 2: counting across many servers | Made 2026-10-30 (posts/sd24); scheduled on Instagram and YouTube |
| 025 | Mon 2 Nov 2026, 9 AM | Real app | How Google Search finds a page: crawl, index, rank | Google Search Central, "How Search works"; Made 2026-10-30 (posts/sd25); scheduled on Instagram and YouTube |
| 026 | Mon 2 Nov 2026, 7 PM | When it fails | Outage: Facebook, Instagram and WhatsApp go dark (Oct 4, 2021) | Meta engineering postmortem; Made 2026-10-30 (posts/sd26); scheduled on Instagram and YouTube |
| 027 | Fri 6 Nov 2026, 9 AM | Quiz / recap | Quiz: TCP or UDP? Five apps, you pick | Made 2026-11-05 (posts/sd27); YouTube scheduled, Instagram waiting on the Business Suite login |
| 028 | Fri 6 Nov 2026, 7 PM | Interview skills | Functional vs non-functional requirements | Made 2026-11-05 (posts/sd28); YouTube scheduled, Instagram waiting on the Business Suite login |
| 029 | Sat 7 Nov 2026, 9 AM | Concept | What's inside an HTTP request and response | Made 2026-11-05 (posts/sd29); YouTube scheduled, Instagram waiting on the Business Suite login |
| 030 | Sat 7 Nov 2026, 7 PM | This vs that | GET vs POST, and why GET should never change data | Made 2026-11-05 (posts/sd30); YouTube scheduled, Instagram waiting on the Business Suite login |
| 031 | Sun 8 Nov 2026, 9 AM | Design | Design a unique ID generator (Snowflake-style IDs) | Made 2026-11-05 (posts/sd31); YouTube scheduled, Instagram waiting on the Business Suite login |
| 032 | Sun 8 Nov 2026, 7 PM | Real app | How an email reaches an inbox | SMTP (RFC 5321), MX records; Made 2026-11-05 (posts/sd32); YouTube scheduled, Instagram waiting on the Business Suite login |
| 033 | Mon 9 Nov 2026, 9 AM | When it fails | Pattern: Retry storm: when every client tries again at once | Made 2026-11-05 (posts/sd33); YouTube scheduled, Instagram waiting on the Business Suite login |
| 034 | Mon 9 Nov 2026, 7 PM | Quiz / recap | Quiz: what do 200, 301, 404, 429 and 503 mean? | Made 2026-11-05 (posts/sd34); YouTube scheduled, Instagram waiting on the Business Suite login |
| 035 | Tue 10 Nov 2026, 9 AM | Interview skills | Back-of-envelope estimation: the method | Made 2026-11-05 (posts/sd35); YouTube scheduled, Instagram waiting on the Business Suite login |
| 036 | Tue 10 Nov 2026, 7 PM | Concept | The TLS handshake: how two strangers agree on a secret | Made 2026-11-05 (posts/sd36); YouTube scheduled, Instagram waiting on the Business Suite login |
| 037 | Wed 11 Nov 2026, 9 AM | This vs that | Forward proxy vs reverse proxy | Made 2026-11-05 (posts/sd37); Instagram and YouTube not scheduled yet |
| 038 | Wed 11 Nov 2026, 7 PM | Design | Design a leaderboard | Made 2026-11-05 (posts/sd38); Instagram and YouTube not scheduled yet |
| 039 | Thu 12 Nov 2026, 9 AM | Real app | How spam filters decide: SPF, DKIM and DMARC | RFC 7208, RFC 6376, RFC 7489; Made 2026-11-05 (posts/sd39); Instagram and YouTube not scheduled yet |
| 040 | Thu 12 Nov 2026, 7 PM | When it fails | Outage: AWS S3 and one mistyped command (Feb 28, 2017) | AWS S3 service disruption summary; Made 2026-11-05 (posts/sd40); Instagram and YouTube not scheduled yet |
| 041 | Fri 13 Nov 2026, 9 AM | Quiz / recap | Recap: the first month in 60 seconds |  |
| 042 | Fri 13 Nov 2026, 7 PM | Interview skills | Latency numbers every engineer should know |  |
| 043 | Sat 14 Nov 2026, 9 AM | Concept | Cookies and sessions: how a site remembers you |  |
| 044 | Sat 14 Nov 2026, 7 PM | This vs that | Authentication vs authorization |  |
| 045 | Sun 15 Nov 2026, 9 AM | Design | Design a notification system, part 1: one API, many channels |  |
| 046 | Sun 15 Nov 2026, 7 PM | Real app | How a card payment at a shop gets approved | Card network flow: acquirer, network, issuer (generic) |
| 047 | Mon 16 Nov 2026, 9 AM | When it fails | Pattern: Thundering herd |  |
| 048 | Mon 16 Nov 2026, 7 PM | Quiz / recap | Quiz: SQL or NoSQL? Five apps, you pick |  |
| 049 | Tue 17 Nov 2026, 9 AM | Interview skills | Powers of two and storage units, fast |  |
| 050 | Tue 17 Nov 2026, 7 PM | Concept | NAT: how your whole home shares one IP address |  |
| 051 | Wed 18 Nov 2026, 9 AM | This vs that | Sessions vs JWTs |  |
| 052 | Wed 18 Nov 2026, 7 PM | Design | Design a notification system, part 2: retries, dedupe, preferences |  |
| 053 | Thu 19 Nov 2026, 9 AM | Real app | How an OTP SMS reaches your phone | Generic flow: app, SMS gateway, carrier |
| 054 | Thu 19 Nov 2026, 7 PM | When it fails | Outage: Cloudflare's regex takes down the WAF (Jul 2, 2019) | Cloudflare blog postmortem |
| 055 | Fri 20 Nov 2026, 9 AM | Quiz / recap | Quiz: spot the single point of failure |  |
| 056 | Fri 20 Nov 2026, 7 PM | Interview skills | Design the API first |  |

## Weeks 7-12: episodes 57-98

| # | Target date | Type | Topic | Check facts against |
|---|---|---|---|---|
| 057 | Sat 21 Nov 2026, 9 AM | Concept | WebSockets: keeping a live line open |  |
| 058 | Sat 21 Nov 2026, 7 PM | This vs that | Hashing vs encryption |  |
| 059 | Sun 22 Nov 2026, 9 AM | Design | Design autocomplete, part 1: the trie |  |
| 060 | Sun 22 Nov 2026, 7 PM | Real app | How FASTag pays a toll | NPCI NETC documentation |
| 061 | Mon 23 Nov 2026, 9 AM | When it fails | Pattern: Cache stampede |  |
| 062 | Mon 23 Nov 2026, 7 PM | Quiz / recap | Estimate: storage for 1 million photos |  |
| 063 | Tue 24 Nov 2026, 9 AM | Interview skills | Sketch the data model |  |
| 064 | Tue 24 Nov 2026, 7 PM | Concept | Webhooks: don't call us, we'll call you |  |
| 065 | Wed 25 Nov 2026, 9 AM | This vs that | Symmetric vs asymmetric encryption |  |
| 066 | Wed 25 Nov 2026, 7 PM | Design | Design autocomplete, part 2: keeping suggestions fresh and fast |  |
| 067 | Thu 26 Nov 2026, 9 AM | Real app | How Aadhaar OTP verification works | UIDAI authentication documentation |
| 068 | Thu 26 Nov 2026, 7 PM | When it fails | Outage: GitLab deletes a production database (Jan 31, 2017) | GitLab postmortem |
| 069 | Fri 27 Nov 2026, 9 AM | Quiz / recap | Quiz: what breaks first when traffic grows 10x? |  |
| 070 | Fri 27 Nov 2026, 7 PM | Interview skills | Draw the high-level diagram |  |
| 071 | Sat 28 Nov 2026, 9 AM | Concept | Database indexes: skipping the full table scan |  |
| 072 | Sat 28 Nov 2026, 7 PM | This vs that | Polling vs long polling vs WebSockets vs SSE |  |
| 073 | Sun 29 Nov 2026, 9 AM | Design | Design a news feed, part 1: posting and storing |  |
| 074 | Sun 29 Nov 2026, 7 PM | Real app | How Uber maps the world in hexagons | Uber H3 (h3geo.org) |
| 075 | Mon 30 Nov 2026, 9 AM | When it fails | Pattern: The expired TLS certificate |  |
| 076 | Mon 30 Nov 2026, 7 PM | Quiz / recap | Recap: the whole network path in 60 seconds |  |
| 077 | Tue 1 Dec 2026, 9 AM | Interview skills | Find the bottleneck |  |
| 078 | Tue 1 Dec 2026, 7 PM | Concept | Transactions and ACID |  |
| 079 | Wed 2 Dec 2026, 9 AM | This vs that | REST vs GraphQL |  |
| 080 | Wed 2 Dec 2026, 7 PM | Design | Design a news feed, part 2: building the feed |  |
| 081 | Thu 3 Dec 2026, 9 AM | Real app | How Instagram makes IDs across shards | Instagram Engineering, "Sharding & IDs at Instagram" |
| 082 | Thu 3 Dec 2026, 7 PM | When it fails | Outage: A CrowdStrike update crashes Windows PCs (Jul 19, 2024) | CrowdStrike root cause analysis |
| 083 | Fri 4 Dec 2026, 9 AM | Quiz / recap | Quiz: REST, GraphQL or gRPC? Three apps, you pick |  |
| 084 | Fri 4 Dec 2026, 7 PM | Interview skills | Talking about trade-offs: "it depends", done right |  |
| 085 | Sat 5 Dec 2026, 9 AM | Concept | Leader-follower replication and replication lag |  |
| 086 | Sat 5 Dec 2026, 7 PM | This vs that | REST vs gRPC |  |
| 087 | Sun 6 Dec 2026, 9 AM | Design | Design a chat app, part 1: one-to-one delivery |  |
| 088 | Sun 6 Dec 2026, 7 PM | Real app | How Stripe stops double charges | Stripe blog on idempotency keys |
| 089 | Mon 7 Dec 2026, 9 AM | When it fails | Pattern: DNS TTL: why a fix takes hours to reach everyone |  |
| 090 | Mon 7 Dec 2026, 7 PM | Quiz / recap | Quiz: replication or sharding? Four problems, you pick |  |
| 091 | Tue 8 Dec 2026, 9 AM | Interview skills | Mistake: jumping straight to microservices |  |
| 092 | Tue 8 Dec 2026, 7 PM | Concept | Connection pooling |  |
| 093 | Wed 9 Dec 2026, 9 AM | This vs that | Vertical vs horizontal scaling |  |
| 094 | Wed 9 Dec 2026, 7 PM | Design | Design a chat app, part 2: group chats |  |
| 095 | Thu 10 Dec 2026, 9 AM | Real app | How Git stores your code | Pro Git, chapter "Git Internals" |
| 096 | Thu 10 Dec 2026, 7 PM | When it fails | Outage: Fastly: one config change breaks big sites (Jun 8, 2021) | Fastly incident summary |
| 097 | Fri 11 Dec 2026, 9 AM | Quiz / recap | Estimate: requests per second for 10 million daily users |  |
| 098 | Fri 11 Dec 2026, 7 PM | Interview skills | Mistake: forgetting what happens when things fail |  |

## Weeks 13-18: episodes 99-140

| # | Target date | Type | Topic | Check facts against |
|---|---|---|---|---|
| 099 | Sat 12 Dec 2026, 9 AM | Concept | Write-ahead log: how a database survives a crash |  |
| 100 | Sat 12 Dec 2026, 7 PM | This vs that | Stateless vs stateful services |  |
| 101 | Sun 13 Dec 2026, 9 AM | Design | Design a chat app, part 3: online status and read receipts |  |
| 102 | Sun 13 Dec 2026, 7 PM | Real app | How a video call connects: WebRTC, STUN, TURN | webrtc.org |
| 103 | Mon 14 Dec 2026, 9 AM | When it fails | Pattern: Split brain |  |
| 104 | Mon 14 Dec 2026, 7 PM | Quiz / recap | Quiz: which load-balancing algorithm fits? |  |
| 105 | Tue 15 Dec 2026, 9 AM | Interview skills | Mistake: over-engineering for 10 users |  |
| 106 | Tue 15 Dec 2026, 7 PM | Concept | LSM trees: why some databases write so fast |  |
| 107 | Wed 16 Dec 2026, 9 AM | This vs that | Monolith vs microservices |  |
| 108 | Wed 16 Dec 2026, 7 PM | Design | Design a web crawler, part 1: the crawl loop |  |
| 109 | Thu 17 Dec 2026, 9 AM | Real app | How WhatsApp's end-to-end encryption works | WhatsApp encryption whitepaper, Signal Protocol docs |
| 110 | Thu 17 Dec 2026, 7 PM | When it fails | Outage: GitHub's 43-second network split (Oct 21, 2018) | GitHub incident analysis |
| 111 | Fri 18 Dec 2026, 9 AM | Quiz / recap | Recap: databases in 60 seconds |  |
| 112 | Fri 18 Dec 2026, 7 PM | Interview skills | Answering "what if traffic grows 10x?" |  |
| 113 | Sat 19 Dec 2026, 9 AM | Concept | MVCC: readers and writers that don't block each other |  |
| 114 | Sat 19 Dec 2026, 7 PM | This vs that | Sync vs async calls |  |
| 115 | Sun 20 Dec 2026, 9 AM | Design | Design a web crawler, part 2: politeness and duplicates |  |
| 116 | Sun 20 Dec 2026, 7 PM | Real app | How Let's Encrypt issues a certificate | ACME, RFC 8555 |
| 117 | Mon 21 Dec 2026, 9 AM | When it fails | Pattern: The bad deploy, and the rollback that saves you |  |
| 118 | Mon 21 Dec 2026, 7 PM | Quiz / recap | Quiz: which index speeds up this query? |  |
| 119 | Tue 22 Dec 2026, 9 AM | Interview skills | When you get a design you've never seen |  |
| 120 | Tue 22 Dec 2026, 7 PM | Concept | Isolation levels: dirty reads and phantom reads |  |
| 121 | Wed 23 Dec 2026, 9 AM | This vs that | Push vs pull |  |
| 122 | Wed 23 Dec 2026, 7 PM | Design | Design "restaurants near me", part 1: indexing locations |  |
| 123 | Thu 24 Dec 2026, 9 AM | Real app | How 1.1.1.1 answers from a nearby city (anycast) | Cloudflare blog |
| 124 | Thu 24 Dec 2026, 7 PM | When it fails | Outage: Knight Capital's 45-minute meltdown (Aug 1, 2012) | SEC order on Knight Capital (2013) |
| 125 | Fri 25 Dec 2026, 9 AM | Quiz / recap | Quiz: queue or direct call? |  |
| 126 | Fri 25 Dec 2026, 7 PM | Interview skills | How to pick a database in an interview |  |
| 127 | Sat 26 Dec 2026, 9 AM | Concept | Bloom filters: "definitely not" in a few bits |  |
| 128 | Sat 26 Dec 2026, 7 PM | This vs that | Redis vs Memcached |  |
| 129 | Sun 27 Dec 2026, 9 AM | Design | Design "restaurants near me", part 2: queries at scale |  |
| 130 | Sun 27 Dec 2026, 7 PM | Real app | How Discord stores its messages | Discord blog, "How Discord Stores Trillions of Messages" (2023) |
| 131 | Mon 28 Dec 2026, 9 AM | When it fails | Pattern: Hot partition |  |
| 132 | Mon 28 Dec 2026, 7 PM | Quiz / recap | Estimate: bandwidth for one 1080p stream |  |
| 133 | Tue 29 Dec 2026, 9 AM | Interview skills | How to explain your caching choices |  |
| 134 | Tue 29 Dec 2026, 7 PM | Concept | LRU: which cache entry gets kicked out |  |
| 135 | Wed 30 Dec 2026, 9 AM | This vs that | Round robin vs least connections |  |
| 136 | Wed 30 Dec 2026, 7 PM | Design | Design file sync, part 1: chunks and hashes |  |
| 137 | Thu 31 Dec 2026, 9 AM | Real app | How Dropbox stores files | Dropbox Tech blog (Magic Pocket) |
| 138 | Thu 31 Dec 2026, 7 PM | When it fails | Outage: Slack's first day back after the holidays (Jan 4, 2021) | Slack Engineering postmortem |
| 139 | Fri 1 Jan 2027, 9 AM | Quiz / recap | Quiz: which cache pattern fits? |  |
| 140 | Fri 1 Jan 2027, 7 PM | Interview skills | How to discuss consistency without hand-waving |  |

## Weeks 19-24: episodes 141-182

| # | Target date | Type | Topic | Check facts against |
|---|---|---|---|---|
| 141 | Sat 2 Jan 2027, 9 AM | Concept | Cache invalidation: TTLs, and why it's hard |  |
| 142 | Sat 2 Jan 2027, 7 PM | This vs that | L4 vs L7 load balancing |  |
| 143 | Sun 3 Jan 2027, 9 AM | Design | Design file sync, part 2: syncing changes and conflicts |  |
| 144 | Sun 3 Jan 2027, 7 PM | Real app | How Twitter built your timeline (as of 2012) | "Timelines at Scale" talk, 2012 |
| 145 | Mon 4 Jan 2027, 9 AM | When it fails | Pattern: The poison message |  |
| 146 | Mon 4 Jan 2027, 7 PM | Quiz / recap | Recap: caching in 60 seconds |  |
| 147 | Tue 5 Jan 2027, 9 AM | Interview skills | Bringing up monitoring and alerts |  |
| 148 | Tue 5 Jan 2027, 7 PM | Concept | Idempotency keys |  |
| 149 | Wed 6 Jan 2027, 9 AM | This vs that | Cache-aside vs write-through vs write-back |  |
| 150 | Wed 6 Jan 2027, 7 PM | Design | Design video streaming, part 1: upload and transcoding |  |
| 151 | Thu 7 Jan 2027, 9 AM | Real app | How Google Docs merges two people typing | Operational transformation; Google Drive blog (2010) |
| 152 | Thu 7 Jan 2027, 7 PM | When it fails | Outage: Google sign-in goes down (Dec 14, 2020) | Google Cloud incident report |
| 153 | Fri 8 Jan 2027, 9 AM | Quiz / recap | Quiz: idempotent or not? Five API calls |  |
| 154 | Fri 8 Jan 2027, 7 PM | Interview skills | Covering security in two minutes |  |
| 155 | Sat 9 Jan 2027, 9 AM | Concept | Retries, exponential backoff and jitter |  |
| 156 | Sat 9 Jan 2027, 7 PM | This vs that | B-tree vs LSM tree |  |
| 157 | Sun 10 Jan 2027, 9 AM | Design | Design video streaming, part 2: storage and CDN |  |
| 158 | Sun 10 Jan 2027, 7 PM | Real app | How Figma does multiplayer | Figma blog, "How Figma's multiplayer technology works" |
| 159 | Mon 11 Jan 2027, 9 AM | When it fails | Pattern: Connection pool exhaustion |  |
| 160 | Mon 11 Jan 2027, 7 PM | Quiz / recap | Quiz: retry storm, thundering herd or cascade? |  |
| 161 | Tue 12 Jan 2027, 9 AM | Interview skills | The 60-second answer: design a URL shortener |  |
| 162 | Tue 12 Jan 2027, 7 PM | Concept | Timeouts: the number everyone forgets to set |  |
| 163 | Wed 13 Jan 2027, 9 AM | This vs that | Row store vs column store |  |
| 164 | Wed 13 Jan 2027, 7 PM | Design | Design video streaming, part 3: adaptive playback |  |
| 165 | Thu 14 Jan 2027, 9 AM | Real app | How Tinder finds people nearby | Tinder Tech blog on geosharding |
| 166 | Thu 14 Jan 2027, 7 PM | When it fails | Outage: Roblox is down for 73 hours (Oct 2021) | Roblox engineering postmortem |
| 167 | Fri 15 Jan 2027, 9 AM | Quiz / recap | Estimate: servers for 100,000 requests a second |  |
| 168 | Fri 15 Jan 2027, 7 PM | Interview skills | The 60-second answer: design a chat app |  |
| 169 | Sat 16 Jan 2027, 9 AM | Concept | Circuit breakers |  |
| 170 | Sat 16 Jan 2027, 7 PM | This vs that | Normalization vs denormalization |  |
| 171 | Sun 17 Jan 2027, 9 AM | Design | Design ticket booking for a rush, part 1: holding a seat |  |
| 172 | Sun 17 Jan 2027, 7 PM | Real app | How Pinterest sharded MySQL | Pinterest Engineering, "Sharding Pinterest" |
| 173 | Mon 18 Jan 2027, 9 AM | When it fails | Pattern: Memory leak: the slow death |  |
| 174 | Mon 18 Jan 2027, 7 PM | Quiz / recap | Quiz: which delivery guarantee does this feature need? |  |
| 175 | Tue 19 Jan 2027, 9 AM | Interview skills | The 60-second answer: design a news feed |  |
| 176 | Tue 19 Jan 2027, 7 PM | Concept | Backpressure |  |
| 177 | Wed 20 Jan 2027, 9 AM | This vs that | Auto-increment IDs vs UUIDs |  |
| 178 | Wed 20 Jan 2027, 7 PM | Design | Design ticket booking for a rush, part 2: a virtual waiting room |  |
| 179 | Thu 21 Jan 2027, 9 AM | Real app | How Facebook scaled memcache | "Scaling Memcache at Facebook" (NSDI 2013) |
| 180 | Thu 21 Jan 2027, 7 PM | When it fails | Outage: Akamai Edge DNS outage (Jul 22, 2021) | Akamai incident summary |
| 181 | Fri 22 Jan 2027, 9 AM | Quiz / recap | Recap: reliability patterns in 60 seconds |  |
| 182 | Fri 22 Jan 2027, 7 PM | Interview skills | The 60-second answer: design a rate limiter |  |

## Weeks 25-30: episodes 183-224

| # | Target date | Type | Topic | Check facts against |
|---|---|---|---|---|
| 183 | Sat 23 Jan 2027, 9 AM | Concept | Pub/sub: one message, many listeners |  |
| 184 | Sat 23 Jan 2027, 7 PM | This vs that | Optimistic vs pessimistic locking |  |
| 185 | Sun 24 Jan 2027, 9 AM | Design | Design a distributed cache, part 1: spreading the keys |  |
| 186 | Sun 24 Jan 2027, 7 PM | Real app | How Facebook stores the social graph | "TAO" (USENIX ATC 2013) |
| 187 | Mon 25 Jan 2027, 9 AM | When it fails | Pattern: Disk full |  |
| 188 | Mon 25 Jan 2027, 7 PM | Quiz / recap | Quiz: what does this design give up during a network split? |  |
| 189 | Tue 26 Jan 2027, 9 AM | Interview skills | A junior answer vs a senior answer |  |
| 190 | Tue 26 Jan 2027, 7 PM | Concept | Kafka: topics, partitions and offsets |  |
| 191 | Wed 27 Jan 2027, 9 AM | This vs that | Batch vs stream processing |  |
| 192 | Wed 27 Jan 2027, 7 PM | Design | Design a distributed cache, part 2: hot keys and failures |  |
| 193 | Thu 28 Jan 2027, 9 AM | Real app | How Amazon kept the shopping cart always on | "Dynamo" paper (SOSP 2007) |
| 194 | Thu 28 Jan 2027, 7 PM | When it fails | Outage: Google Cloud network congestion (Jun 2, 2019) | Google Cloud incident report |
| 195 | Fri 29 Jan 2027, 9 AM | Quiz / recap | Quiz: strong or eventual consistency? Five features |  |
| 196 | Fri 29 Jan 2027, 7 PM | Interview skills | Follow-up questions interviewers love |  |
| 197 | Sat 30 Jan 2027, 9 AM | Concept | Consumer groups: how Kafka shares the work |  |
| 198 | Sat 30 Jan 2027, 7 PM | This vs that | Message queue vs event stream |  |
| 199 | Sun 31 Jan 2027, 9 AM | Design | Design a key-value store, part 1: API and partitioning |  |
| 200 | Sun 31 Jan 2027, 7 PM | Real app | How LinkedIn built Kafka | Jay Kreps, "The Log" (2013) |
| 201 | Mon 1 Feb 2027, 9 AM | When it fails | Pattern: Noisy neighbour |  |
| 202 | Mon 1 Feb 2027, 7 PM | Quiz / recap | Estimate: a chat app's message storage after one year |  |
| 203 | Tue 2 Feb 2027, 9 AM | Interview skills | How to recover when you get stuck |  |
| 204 | Tue 2 Feb 2027, 7 PM | Concept | CAP theorem: what you give up during a network split |  |
| 205 | Wed 3 Feb 2027, 9 AM | This vs that | At-most-once vs at-least-once vs exactly-once |  |
| 206 | Wed 3 Feb 2027, 7 PM | Design | Design a key-value store, part 2: replication and quorums |  |
| 207 | Thu 4 Feb 2027, 9 AM | Real app | How Slack delivers messages in real time | Slack Engineering blog |
| 208 | Thu 4 Feb 2027, 7 PM | When it fails | Outage: Salesforce and a DNS change (May 11, 2021) | Salesforce root cause statement |
| 209 | Fri 5 Feb 2027, 9 AM | Quiz / recap | Quiz: what's wrong with this rate limiter? |  |
| 210 | Fri 5 Feb 2027, 7 PM | Interview skills | Using the whiteboard well |  |
| 211 | Sat 6 Feb 2027, 9 AM | Concept | Eventual consistency: why a like count jumps around |  |
| 212 | Sat 6 Feb 2027, 7 PM | This vs that | Choreography vs orchestration |  |
| 213 | Sun 7 Feb 2027, 9 AM | Design | Design a key-value store, part 3: repair and failure detection |  |
| 214 | Sun 7 Feb 2027, 7 PM | Real app | How a trading app streams live prices | Zerodha Kite Connect WebSocket docs |
| 215 | Mon 8 Feb 2027, 9 AM | When it fails | Pattern: Race condition: two people book the same seat |  |
| 216 | Mon 8 Feb 2027, 7 PM | Quiz / recap | Recap: queues, streams and pub/sub in 60 seconds |  |
| 217 | Tue 9 Feb 2027, 9 AM | Interview skills | What interviewers listen for |  |
| 218 | Tue 9 Feb 2027, 7 PM | Concept | Quorums: N, R and W |  |
| 219 | Wed 10 Feb 2027, 9 AM | This vs that | Strong vs eventual consistency |  |
| 220 | Wed 10 Feb 2027, 7 PM | Design | Design ride hailing, part 1: drivers' live locations |  |
| 221 | Thu 11 Feb 2027, 9 AM | Real app | How a streaming app gets ready for a cricket final | Disney+ Hotstar tech blog and public talks |
| 222 | Thu 11 Feb 2027, 7 PM | When it fails | Outage: Atlassian deletes customer sites (Apr 2022) | Atlassian post-incident review |
| 223 | Fri 12 Feb 2027, 9 AM | Quiz / recap | Quiz: which isolation level prevents this bug? |  |
| 224 | Fri 12 Feb 2027, 7 PM | Interview skills | A 4-week system design study plan |  |

## Weeks 31-36: episodes 225-266

| # | Target date | Type | Topic | Check facts against |
|---|---|---|---|---|
| 225 | Sat 13 Feb 2027, 9 AM | Concept | Leader election and heartbeats |  |
| 226 | Sat 13 Feb 2027, 7 PM | This vs that | Leader-follower vs leaderless replication |  |
| 227 | Sun 14 Feb 2027, 9 AM | Design | Design ride hailing, part 2: matching a rider to a driver |  |
| 228 | Sun 14 Feb 2027, 7 PM | Real app | How a food app assigns your delivery partner (simplified) | Swiggy Bytes (Swiggy tech blog) |
| 229 | Mon 15 Feb 2027, 9 AM | When it fails | Pattern: Deadlock |  |
| 230 | Mon 15 Feb 2027, 7 PM | Quiz / recap | Quiz: pick the partition key |  |
| 231 | Tue 16 Feb 2027, 9 AM | Interview skills | Books and resources worth your time |  |
| 232 | Tue 16 Feb 2027, 7 PM | Concept | Raft: how servers agree on one log |  |
| 233 | Wed 17 Feb 2027, 9 AM | This vs that | Range vs hash partitioning |  |
| 234 | Wed 17 Feb 2027, 7 PM | Design | Design ride hailing, part 3: trip state and surge pricing |  |
| 235 | Thu 18 Feb 2027, 9 AM | Real app | How Google Maps predicts your ETA | DeepMind blog on traffic prediction (2020) |
| 236 | Thu 18 Feb 2027, 7 PM | When it fails | Outage: The 2012 leap second (Jun 30, 2012) | Public reports from affected sites and the Linux kernel fix |
| 237 | Fri 19 Feb 2027, 9 AM | Quiz / recap | Estimate: cache size for the hottest 20% of data |  |
| 238 | Fri 19 Feb 2027, 7 PM | Interview skills | Reading engineering blogs for interview prep |  |
| 239 | Sat 20 Feb 2027, 9 AM | Concept | Clock skew: why timestamps lie |  |
| 240 | Sat 20 Feb 2027, 7 PM | This vs that | OLTP vs OLAP |  |
| 241 | Sun 21 Feb 2027, 9 AM | Design | Design a collaborative editor, part 1: why edits collide |  |
| 242 | Sun 21 Feb 2027, 7 PM | Real app | How Shopify survives flash sales | Shopify Engineering blog |
| 243 | Mon 22 Feb 2027, 9 AM | When it fails | Pattern: N+1 queries |  |
| 244 | Mon 22 Feb 2027, 7 PM | Quiz / recap | Quiz: find the race condition |  |
| 245 | Tue 23 Feb 2027, 9 AM | Interview skills | Writing a design doc at work |  |
| 246 | Tue 23 Feb 2027, 7 PM | Concept | Lamport clocks: ordering events without a shared clock |  |
| 247 | Wed 24 Feb 2027, 9 AM | This vs that | Containers vs virtual machines |  |
| 248 | Wed 24 Feb 2027, 7 PM | Design | Design a collaborative editor, part 2: OT and CRDTs |  |
| 249 | Thu 25 Feb 2027, 9 AM | Real app | Why Prime Video moved a service back to a monolith | Prime Video Tech blog (2023) |
| 250 | Thu 25 Feb 2027, 7 PM | When it fails | Outage: Cloudflare's leap second bug (Jan 1, 2017) | Cloudflare blog postmortem |
| 251 | Fri 26 Feb 2027, 9 AM | Quiz / recap | Recap: distributed systems in 60 seconds |  |
| 252 | Fri 26 Feb 2027, 7 PM | Interview skills | Mistake: ignoring how big the data is |  |
| 253 | Sat 27 Feb 2027, 9 AM | Concept | Two-phase commit |  |
| 254 | Sat 27 Feb 2027, 7 PM | This vs that | Blue-green vs canary deployments |  |
| 255 | Sun 28 Feb 2027, 9 AM | Design | Design a metrics system, part 1: collecting time series |  |
| 256 | Sun 28 Feb 2027, 7 PM | Real app | How Wikipedia serves the world | Wikimedia infrastructure docs (wikitech) |
| 257 | Mon 1 Mar 2027, 9 AM | When it fails | Pattern: Head-of-line blocking |  |
| 258 | Mon 1 Mar 2027, 7 PM | Quiz / recap | Quiz: guess the outage from three clues |  |
| 259 | Tue 2 Mar 2027, 9 AM | Interview skills | Cost is a requirement too |  |
| 260 | Tue 2 Mar 2027, 7 PM | Concept | The saga pattern |  |
| 261 | Wed 3 Mar 2027, 9 AM | This vs that | Logs vs metrics vs traces |  |
| 262 | Wed 3 Mar 2027, 7 PM | Design | Design a metrics system, part 2: alerts |  |
| 263 | Thu 4 Mar 2027, 9 AM | Real app | How Cloudflare stops a DDoS attack | Cloudflare blog |
| 264 | Thu 4 Mar 2027, 7 PM | When it fails | Outage: Cloudflare's data-center config change (Jun 21, 2022) | Cloudflare blog postmortem |
| 265 | Fri 5 Mar 2027, 9 AM | Quiz / recap | Quiz: monolith or microservices for this team? |  |
| 266 | Fri 5 Mar 2027, 7 PM | Interview skills | Designing for phones on flaky networks |  |

## Weeks 37-41: episodes 267-300

| # | Target date | Type | Topic | Check facts against |
|---|---|---|---|---|
| 267 | Sat 6 Mar 2027, 9 AM | Concept | The outbox pattern |  |
| 268 | Sat 6 Mar 2027, 7 PM | This vs that | SLA vs SLO vs SLI |  |
| 269 | Sun 7 Mar 2027, 9 AM | Design | Design a search engine, part 1: the inverted index |  |
| 270 | Sun 7 Mar 2027, 7 PM | Real app | How Flipkart gets ready for Big Billion Days (simplified) | Flipkart Tech blog |
| 271 | Mon 8 Mar 2027, 9 AM | When it fails | Pattern: The unsafe database migration |  |
| 272 | Mon 8 Mar 2027, 7 PM | Quiz / recap | Estimate: a year of server logs |  |
| 273 | Tue 9 Mar 2027, 9 AM | Interview skills | How to talk about multi-region |  |
| 274 | Tue 9 Mar 2027, 7 PM | Concept | Event sourcing |  |
| 275 | Wed 10 Mar 2027, 9 AM | This vs that | Serverless vs servers |  |
| 276 | Wed 10 Mar 2027, 7 PM | Design | Design a search engine, part 2: ranking and serving |  |
| 277 | Thu 11 Mar 2027, 9 AM | Real app | How Kubernetes restarts a crashed app | Kubernetes documentation |
| 278 | Thu 11 Mar 2027, 7 PM | When it fails | Outage: Azure's leap day certificate bug (Feb 29, 2012) | Microsoft Azure blog summary |
| 279 | Fri 12 Mar 2027, 9 AM | Quiz / recap | Quiz: spot three mistakes in this interview answer |  |
| 280 | Fri 12 Mar 2027, 7 PM | Interview skills | How to talk about migrations and rollouts |  |
| 281 | Sat 13 Mar 2027, 9 AM | Concept | CQRS |  |
| 282 | Sat 13 Mar 2027, 7 PM | This vs that | Full-text search vs SQL LIKE |  |
| 283 | Sun 14 Mar 2027, 9 AM | Design | Design a payment system, part 1: the ledger |  |
| 284 | Sun 14 Mar 2027, 7 PM | Real app | How a chatbot streams its answer word by word | Server-sent events; AI provider streaming API docs |
| 285 | Mon 15 Mar 2027, 9 AM | When it fails | Pattern: Load shedding: failing on purpose |  |
| 286 | Mon 15 Mar 2027, 7 PM | Quiz / recap | Recap: the classic designs in 60 seconds |  |
| 287 | Tue 16 Mar 2027, 9 AM | Interview skills | A full design answer in 90 seconds: notifications |  |
| 288 | Tue 16 Mar 2027, 7 PM | Concept | Service discovery |  |
| 289 | Wed 17 Mar 2027, 9 AM | This vs that | Geohash vs quadtree |  |
| 290 | Wed 17 Mar 2027, 7 PM | Design | Design a payment system, part 2: idempotency and retries |  |
| 291 | Thu 18 Mar 2027, 9 AM | Real app | How "search by meaning" works: embeddings and vector search | pgvector or FAISS documentation |
| 292 | Thu 18 Mar 2027, 7 PM | When it fails | Outage: Optus goes down across Australia (Nov 8, 2023) | Optus statement and the Senate inquiry |
| 293 | Fri 19 Mar 2027, 9 AM | Quiz / recap | Quiz: Redis, Kafka, Postgres, S3 or Elasticsearch? Pick the tool |  |
| 294 | Fri 19 Mar 2027, 7 PM | Interview skills | What to do in the last 5 minutes |  |
| 295 | Sat 20 Mar 2027, 9 AM | Concept | API gateway |  |
| 296 | Sat 20 Mar 2027, 7 PM | This vs that | Fan-out on write vs fan-out on read |  |
| 297 | Sun 21 Mar 2027, 9 AM | Design | Design a payment system, part 3: reconciliation |  |
| 298 | Sun 21 Mar 2027, 7 PM | Real app | How AI servers answer many people at once: batching and the KV cache | vLLM paper (PagedAttention, 2023) |
| 299 | Mon 22 Mar 2027, 9 AM | When it fails | Outage: AWS us-east-1 and DynamoDB DNS (Oct 20, 2025) | AWS post-event summary |
| 300 | Mon 22 Mar 2027, 7 PM | Quiz / recap | Episode 300: the whole map in 60 seconds |  |

## After 300

The pillars still have plenty left, so there is room for 1,000+ episodes:

- More "Design" parts: ad click counting, a stock exchange, a hotel booking site, a job scheduler,
  a distributed lock service.
- More "Real app" episodes, as new engineering blog posts and talks come out.
- New outages, from postmortems published after this list was written.
- "Part 2" deep dives on the best-performing concepts.
- Remakes of the top 20 episodes with what the comments asked for.
