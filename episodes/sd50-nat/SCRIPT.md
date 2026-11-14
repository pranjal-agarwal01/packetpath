# SCRIPT v1 — sd50-nat (2026-11-14)

**Topic:** NAT: how your whole home shares one IP address (TOPICS.md episode 050)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 118 words.
**Hook:** "Your home has one public IP address. Your devices can't share it without this table." Scores 73.0 (scored with digits; spoken as words) with `tools/ig/hookscore.py`.

Fact check (concept; the table rows are labelled SIMPLIFIED):
- IPv4 addresses are 32 bits: about 4.3 billion in total ("about four billion").
- Home routers usually get one public IPv4 address from the provider (some providers share even that, CGNAT; the
  script says "usually just one").
- Devices at home use private addresses (RFC 1918 ranges such as 192.168.0.0/16) that aren't routed on the internet.
- The router does NAPT/port translation: it rewrites an outgoing packet's source address and port to its public
  address and a port of its choosing, and keeps a translation table; replies to that public port are rewritten back
  and forwarded to the device.
- An unsolicited inbound packet matches no entry and is dropped by default (port forwarding or UPnP can open one),
  so the script says "by default".

---

## Line 1

    Your home has one public IP address. Your devices can't share it without this table.

## Line 2

    IPv4 has only about four billion addresses, so your provider usually gives your router just one.

## Line 3

    Inside, each device gets a private address that only works at home.

## Line 4

    Your laptop sends a request. The router swaps in its public address and a port, and notes it in a table.

## Line 5

    The reply comes back to that port, and the router passes it to your laptop.

## Line 6

    A packet with no entry gets dropped, so by default, strangers can't start a connection to you.

## Line 7

    Private inside, one address outside, and a table in between. That's NAT.

## Line 8

    Save this for your interview, and follow for part fifty-one.
