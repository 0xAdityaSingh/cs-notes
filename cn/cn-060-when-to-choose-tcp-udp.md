---
course: Computer Networks
module: 7
module_name: "Transport Layer"
order: 60
title: "When to choose TCP/UDP"
difficulty: Core
tags: [cn, cn-module-7]
status: todo
---
# When to choose TCP/UDP

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 7: Transport Layer</span>

> [!abstract] Concept
> Choose **TCP** when every byte must arrive **correctly and in order** and a little extra latency is acceptable. Choose **UDP** when **low latency** matters more than perfect delivery, when old data is useless if late, when you need **broadcast/multicast**, or when you want to implement your own reliability on top (like QUIC).

## Key Points

- **TCP:** web pages and APIs (HTTP/1.1, HTTP/2), file transfer, email, SSH, database connections.
- **UDP:** live voice and video, online games, DNS lookups, DHCP, streaming telemetry, VPN tunnels (WireGuard).
- TCP suffers **head-of-line blocking**: one lost segment delays everything after it.
- Real-time apps would rather **skip** a lost video frame than wait for its retransmission.
- **QUIC** (HTTP/3) runs on UDP to avoid kernel TCP limitations, combining reliability, multiplexed streams without head-of-line blocking, and built-in TLS.
- Firewalls and NATs handle TCP more predictably; some networks throttle or block UDP.

## Example

| | TCP | UDP |
|---|---|---|
| Connection | Handshake required | Connectionless |
| Reliability | Retransmits lost data | Best effort |
| Ordering | Guaranteed | Not guaranteed |
| Flow / congestion control | Yes | No (application's job) |
| Header size | 20–60 bytes | 8 bytes |
| Data model | Byte stream | Messages (datagrams) |
| Broadcast / multicast | No | Yes |
| Typical uses | HTTP/1.1–2, SSH, email, file transfer | DNS, VoIP, gaming, video calls, QUIC |

## Interview Questions

> [!question]- When would you choose UDP over TCP?
> When latency matters more than reliability (voice, video, games), when late data is useless, for small request-response exchanges like DNS, for broadcast or multicast, or when the application provides its own reliability and congestion control (QUIC).

> [!question]- What is head-of-line blocking in TCP?
> Because TCP delivers bytes strictly in order, one lost segment holds back all later data, even if it has already arrived, until the missing segment is retransmitted. This hurts multiplexed protocols like HTTP/2.

> [!question]- Why does HTTP/3 use UDP?
> QUIC runs over UDP so it can implement independent streams (no TCP head-of-line blocking), faster handshakes combined with TLS 1.3, and connection migration, while being deployable in user space without changing OS TCP stacks or middleboxes.

---
[[cn-059-tcp-iii-congestion-control-and-connection-closing|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-061-application-layer-introduction|Next →]]
