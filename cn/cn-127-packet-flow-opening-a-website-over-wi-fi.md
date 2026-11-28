---
course: Computer Networks
module: 13
module_name: "Wireless Networking"
order: 127
title: "Packet Flow: Opening a website over Wi-Fi"
difficulty: Core
tags: [cn, cn-module-13]
status: todo
---
# Packet Flow: Opening a website over Wi-Fi

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 13: Wireless Networking</span>

> [!abstract] Concept
> Opening a website over Wi-Fi ties the whole stack together. The laptop is already **associated and has keys**; it then needs the **gateway's MAC (ARP)**, the site's **IP (DNS)**, a **TCP connection**, a **TLS session**, and finally the **HTTP request**. Every frame crosses the air as an encrypted **802.11 frame** that the AP acknowledges and re-frames as **Ethernet** toward the router, which applies **NAT** and sends it to the internet.

## Key Points

- Already done: association, 4-way handshake, DHCP (IP, gateway, DNS server).
- **ARP** for the default gateway's MAC, unless it's already cached ([[cn-022-address-resolution-protocol|ARP]]).
- **DNS** query to the resolver for the site's IP ([[cn-077-dns|DNS]]).
- **TCP 3-way handshake** with the server ([[cn-057-tcp-i-connection-setup-and-numbering|TCP]]), then a **TLS handshake** ([[cn-066-https-and-tls|HTTPS and TLS]]).
- **HTTP GET** over TLS; the response comes back the same way.
- On the air: each frame is encrypted with the PTK and ACKed by the AP; the AP **bridges** 802.11 to 802.3 Ethernet.
- The home router performs **NAT**, rewriting the private source IP and port to its public IP ([[cn-072-nat-and-why-do-we-need-it|NAT]]).

## Example

```mermaid
sequenceDiagram
    participant L as Laptop
    participant AP as Wi-Fi AP
    participant R as Router (NAT)
    participant DNS as DNS resolver
    participant S as Web server
    L->>AP: ARP who-has gateway (802.11, encrypted)
    AP->>L: ACK, then ARP reply with router MAC
    L->>DNS: DNS query example.com (via AP and router)
    DNS->>L: A record 203.0.113.10
    L->>S: TCP SYN (router NATs the source IP and port)
    S->>L: SYN-ACK
    L->>S: ACK
    L->>S: TLS ClientHello
    S->>L: ServerHello, certificate, keys
    L->>S: HTTP GET / (encrypted)
    S->>L: 200 OK + HTML
    Note over L,AP: Every wireless frame is ACKed by the AP
```

## Interview Questions

> [!question]- Walk through what happens when you open a website on Wi-Fi.
> After association, keys and DHCP, the laptop ARPs for the gateway, resolves the domain via DNS, opens a TCP connection to the server's IP, performs a TLS handshake, and sends an HTTP GET. Frames go encrypted over the air to the AP, which bridges them to Ethernet; the router applies NAT and forwards them to the internet, and the response returns along the reverse path.

> [!question]- What does the access point do with frames from the laptop?
> It receives the 802.11 frame, sends an ACK, decrypts it with the session key, and forwards the payload as an Ethernet frame on the wired side (rewriting the MAC header), and the reverse for downstream traffic.

> [!question]- Where does NAT happen in this flow, and why?
> At the home router: the laptop has a private IP, so the router replaces the source address and port with its public IP and a mapped port, and keeps a translation table to deliver replies back to the laptop.

---
[[cn-126-wi-fi-security|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-128-introduction-to-network-performance|Next →]]
