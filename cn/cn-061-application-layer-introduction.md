---
course: Computer Networks
module: 8
module_name: "Application Layer"
order: 61
title: "Application Layer Introduction"
difficulty: Basic
tags: [cn, cn-module-8]
status: todo
---
# Application Layer Introduction

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 8: Application Layer</span>

> [!abstract] Concept
> The **application layer** is the top layer, where network applications and their **protocols** live: the web (HTTP), email (SMTP, IMAP), name lookup (DNS), file transfer (FTP) and many more. It defines the **messages** applications exchange (their format, order and meaning) and relies on the transport layer (TCP or UDP) underneath to deliver them.

## Key Points

- Application-layer protocols define message types, syntax, semantics and rules for when to send what.
- Two architectures: **client-server** (web, email) and **peer-to-peer** (BitTorrent, some VoIP).
- Processes talk through **sockets**, addressed by **IP address + port** (HTTP 80, HTTPS 443, DNS 53, SMTP 25).
- Each app picks a transport based on its needs: reliability (TCP), low latency / tolerance to loss (UDP), or QUIC for both.
- Open protocols are defined in **RFCs** (HTTP, SMTP); proprietary ones are app-specific (e.g. some messaging apps).
- In the TCP/IP model this layer also covers the OSI presentation and session layers (encoding, encryption, sessions).

## Example

| Application | Protocol | Transport | Default port |
|---|---|---|---|
| Web | HTTP / HTTPS | TCP (HTTP/3: QUIC over UDP) | 80 / 443 |
| Name lookup | DNS | UDP (TCP for large replies) | 53 |
| Sending email | SMTP | TCP | 25 / 587 |
| Reading email | IMAP / POP3 | TCP | 143 (993) / 110 (995) |
| File transfer | FTP | TCP | 21 (control), 20 (data) |
| Remote shell | SSH | TCP | 22 |

## Interview Questions

> [!question]- What does the application layer do?
> It provides network services directly to applications and defines the protocols (message formats and rules) they use to communicate, such as HTTP, DNS, SMTP and FTP.

> [!question]- Client-server vs peer-to-peer architecture?
> Client-server has an always-on server with a fixed address that serves many clients. Peer-to-peer has end hosts communicating directly, each acting as both client and server, which scales with the number of peers but is harder to manage.

> [!question]- How does an application choose between TCP and UDP?
> TCP if it needs reliable, ordered delivery (web pages, email, file transfer). UDP if it values low latency and can tolerate or handle loss itself (DNS queries, VoIP, gaming, streaming), or QUIC to get reliability with lower latency.

---
[[cn-060-when-to-choose-tcp-udp|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-062-http-request-response-model|Next →]]
