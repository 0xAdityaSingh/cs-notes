---
course: Computer Networks
module: 8
module_name: "Application Layer"
order: 71
title: "Email Protocols"
difficulty: Basic
tags: [cn, cn-module-8]
status: todo
---
# Email Protocols

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 8: Application Layer</span>

> [!abstract] Concept
> Email uses different protocols for **sending** and **reading**. **SMTP** pushes mail from your client to your mail server and between mail servers. **IMAP** and **POP3** let your client retrieve mail from your mailbox. **DNS MX records** tell senders which server handles mail for a domain.

## Key Points

- **SMTP:** push protocol over TCP; port 25 for server-to-server, **587** (STARTTLS) or 465 (implicit TLS) for client submission.
- **POP3** (110 / 995): downloads mail and usually deletes it from the server; simple, single-device.
- **IMAP** (143 / 993): mail stays on the server with folders and flags synced across devices.
- Webmail (Gmail in a browser) uses HTTPS between the browser and the provider, SMTP between providers.
- Anti-spoofing: **SPF** (allowed sending IPs), **DKIM** (signed messages), **DMARC** (policy for failures).
- **MIME** encodes attachments and non-ASCII content inside the text-based message.

## Example

```mermaid
sequenceDiagram
    participant A as Alice's client
    participant MA as Alice's mail server
    participant DNS
    participant MB as Bob's mail server
    participant B as Bob's client
    A->>MA: SMTP submit (port 587)
    MA->>DNS: MX record for bob-domain.com?
    DNS-->>MA: mx.bob-domain.com
    MA->>MB: SMTP relay (port 25)
    B->>MB: IMAP fetch (port 993)
    MB-->>B: Alice's message
```

## Interview Questions

> [!question]- Which protocols are used for sending and receiving email?
> SMTP sends mail (client to server and server to server); IMAP or POP3 retrieve it from the recipient's mailbox.

> [!question]- IMAP vs POP3?
> IMAP keeps mail on the server and syncs folders and read status across devices. POP3 downloads messages to one device and typically removes them from the server.

> [!question]- How does a mail server know where to deliver mail for a domain?
> It looks up the domain's MX records in DNS, which list the mail servers that accept mail for that domain, in priority order.

---
[[cn-070-file-transfer-protocol|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-072-nat-and-why-do-we-need-it|Next →]]
