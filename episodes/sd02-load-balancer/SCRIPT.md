# SCRIPT v1 — sd02-load-balancer (2026-10-12)

**Topic:** How a load balancer works (TOPICS.md episode 002)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2
**Pacing:** tools/pace.py after recording (about 0.65s between lines, 0.45s after a sentence, 0.2s at a comma)
**Target:** about 50s. 104 words, the same length as Episode 01 (47.9s once paced).
**Hook:** "A million users, but your app has only one server." Scores 87 with `/ig-reel hookscore.py` (strong; the bar is 70).
**Loop:** the recap ends on "a million users", echoing the hook.

Fact check (all standard, nothing that needs a number):
- A load balancer sits in front of a pool of servers. Users reach one address and it forwards
  each request to one server.
- Round robin hands requests to the servers in turn (1, 2, 3, back to 1).
- Health checks: it keeps testing each server and stops sending traffic to one that fails.
  The interval varies by product, so the script doesn't give one.
- Horizontal scaling means adding more machines rather than a bigger one.
- "A million users" and "big sale tonight" are scenarios, not claims.

---

## Line 1 — Hook (Frame 1)

    A million users, but your app has only one server. It won't last.

## Line 2 — More servers (Frame 2)

    So you add two more servers. But your users only know one address.

## Line 3 — Load balancer (Frame 3)

    Enter the load balancer. Like a restaurant host, it meets every request first, and picks a server.

## Line 4 — Round robin (Frame 4)

    The simplest rule is round robin: one, two, three, and back to one.

## Line 5 — Health checks (Frame 5)

    It also runs health checks. If a server dies, it stops getting traffic.

## Line 6 — Scale (Frame 6)

    Big sale tonight? Add servers behind it. Users never notice. That's horizontal scaling.

## Line 7 — Recap (Frame 7)

    Load balancer, round robin, health checks, horizontal scaling. One address, a million users.

## Line 8 — Close (Frame 8)

    Save this for your interview, and follow for part three.
