# SCRIPT v1 — sd37-proxies (2026-11-05)

**Topic:** Forward proxy vs reverse proxy (TOPICS.md episode 037)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 113 words.
**Hook:** "Forward or reverse proxy? Don't mix them up. One question tells you which." Scores 78.0 with `tools/ig/hookscore.py`.

Fact check:
- A forward proxy is set up on the client side (browser or OS proxy settings, or the network) and makes requests to outside servers on the clients' behalf. Organisations use it to filter, cache and log outbound traffic.
- The destination server's connection comes from the proxy, hence "only talks to the proxy". Some proxies still pass the client's address in a header such as X-Forwarded-For, so the script doesn't promise anonymity.
- A reverse proxy sits in front of origin servers. Clients connect to it as if it were the site, and it forwards each request to a backend: load balancing, TLS termination ("handles HTTPS"), caching. Examples: Nginx, HAProxy, Cloudflare.
- Rule of thumb: a forward proxy acts for the clients, a reverse proxy acts for the servers.

---

## Line 1

    Forward or reverse proxy? Don't mix them up. One question tells you which.

## Line 2

    A forward proxy sits in front of clients, like every laptop on an office network.

## Line 3

    Your request goes to it first, and it goes out to the website for you.

## Line 4

    The website only talks to the proxy, which can also block sites and cache pages.

## Line 5

    A reverse proxy sits in front of servers. You connect to it, and it picks a server.

## Line 6

    It balances load, handles HTTPS and caching, and you never see the servers behind it.

## Line 7

    So ask: who does it work for? Forward, the clients. Reverse, the servers.

## Line 8

    Save this for your interview, and follow for part thirty-eight.
