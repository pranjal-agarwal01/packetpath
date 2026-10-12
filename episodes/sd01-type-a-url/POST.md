# Instagram post — System Design 01

**Caption**

What actually happens when you type google.com and press enter?

It's one of the most common system design interview questions. Here's the full answer in 7 steps:

1. URL: the browser parses it and checks its cache
2. DNS: the name becomes an IP address
3. TCP: a three-way handshake (SYN, SYN-ACK, ACK)
4. TLS: certificate check + encryption keys
5. HTTP: the browser sends GET /
6. Server: a load balancer routes it, a server builds the page
7. Render: HTML, CSS and JS become pixels

All of that in well under a second. (Timings shown are typical, not exact.)

Save this for your next interview, and follow for System Design 02.

**Hashtags**

#systemdesign #softwareengineering #codinginterview #webdevelopment #networking #dns #computerscience #programming #backend #techexplained

**Cover frame:** 4.95s (google.com assembled, enter key pressed)
