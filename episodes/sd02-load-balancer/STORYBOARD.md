---
format: 1080x1920
duration: about 50s (cap 90s)
message: "A load balancer gives many servers one address, hands out requests in turn, skips dead servers, and lets you add servers without users noticing"
arc: concept explainer (problem hook → six steps on one strip → recap → close)
audience: developers and CS students preparing for system design interviews
version: v1 (for review)
---

# Storyboard v1 — How a load balancer works

Same format as Episode 01 v4: header "PACKET PATH · SYSTEM DESIGN · 02", word-synced captions
at the top, a static stage strip, and one calm picture per step below it (three elements at
most, revealed one at a time). Black and white wireframes only. Every panel fades in and out the
same way. The 126 BPM series beat, a whoosh on each panel change, and a tick when a stage is done.

**Strip (6 stages):** ONE · MORE · LB · TURNS · HEALTH · SCALE

**Cast of shapes (used in every panel, so viewers learn them once):**
- **Users:** a small cluster of dots on the left, labelled USERS
- **Address:** one pill reading `app.com`
- **Load balancer:** a wide, flat wireframe box labelled LOAD BALANCER
- **Servers:** tall wireframe cubes labelled S1, S2, S3…
- **Requests:** small solid white squares (the packet from Episode 01) moving along thin lines

## Frame 1 — Hook (Line 1) · stage ONE

"A million users, but your app has only one server. It won't last."

The USERS cluster on the left and one server cube on the right, joined by a line. Requests
stream along the line into the server. On "won't last", the server's edges turn dashed and dim:
it's overloaded.

## Frame 2 — More servers (Line 2) · stage MORE

"So you add two more servers. But your users only know one address."

Three server cubes (S1, S2, S3) on the right. On the left, USERS → the `app.com` pill. On
"one address", a speech bubble appears between the pill and the servers: "which one?"

## Frame 3 — Load balancer (Line 3) · stage LB

"Enter the load balancer. Like a restaurant host, it meets every request first, and picks a server."

The LOAD BALANCER box drops in between `app.com` and the three servers, with thin lines fanning
out to each one. On "meets every request", one request travels into the box. On "picks a
server", it leaves along one line to S2.

## Frame 4 — Round robin (Line 4) · stage TURNS

"The simplest rule is round robin: one, two, three, and back to one."

The same layout. Each spoken number sends one request: "one" to S1, "two" to S2, "three" to S3,
"back to one" to S1 again. The line being used lights up white, and the others stay grey. A small
tag reads ROUND ROBIN.

## Frame 5 — Health checks (Line 5) · stage HEALTH

"It also runs health checks. If a server dies, it stops getting traffic."

Small dashed pings go from the box to each server, and each server answers with a tick. On
"dies", S2 turns dashed and gets a ✕, and its line fades out. Requests keep flowing, but only to
S1 and S3.

## Frame 6 — Scale (Line 6) · stage SCALE

"Big sale tonight? Add servers behind it. Users never notice. That's horizontal scaling."

On "add servers", S4 and S5 slide in under S3 and get their own lines. The left side
(USERS → `app.com`) doesn't change at all, which is the point of "users never notice". On
"horizontal scaling", a tag appears: HORIZONTAL SCALING.

## Frame 7 — Recap (Line 7) · all stages

"Load balancer, round robin, health checks, horizontal scaling. One address, a million users."

The panel clears to the four terms as a list, each lighting as it's spoken (names only, one lit
at a time, like Episode 01's recap). On "one address", the full picture returns small: USERS →
`app.com` → LOAD BALANCER → five servers.

## Frame 8 — Close (Line 8)

"Save this for your interview, and follow for part three."

Episode 01's close: the bookmark fills on "save", "Save this. for your next interview", then
the pill FOLLOW FOR PART 3 →.

## Cover

`brand/src/cover-sd02.html` from the Episode 01 template, with the two title lines
"One address." / "Many servers." and the 6-stage strip under them, labelled
"SYSTEM DESIGN · 02".
