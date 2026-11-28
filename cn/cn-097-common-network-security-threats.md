---
course: Computer Networks
module: 11
module_name: "Network Security"
order: 97
title: "Common Network Security Threats"
difficulty: Basic
tags: [cn, cn-module-11]
status: todo
---
# Common Network Security Threats

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 11: Network Security</span>

> [!abstract] Concept
> Common network threats target different layers and different parts of the CIA triad. They include **eavesdropping**, **man-in-the-middle**, **spoofing**, **denial of service**, **malware**, **phishing** and attacks on core protocols like **ARP** and **DNS**. Knowing how each works is the basis for choosing defences.

## Key Points

- **Sniffing / eavesdropping:** capturing unencrypted traffic. Defence: encryption (TLS, VPN, WPA3).
- **Man-in-the-middle (MITM):** attacker relays and alters traffic between two parties. Defence: TLS with certificate validation, HSTS.
- **Spoofing:** forging IP, MAC, ARP or email sender identity. Defence: ingress filtering, DAI, SPF/DKIM/DMARC.
- **DoS / DDoS:** flooding a target (SYN flood, UDP flood, amplification). Defence: rate limiting, SYN cookies, scrubbing services/CDNs.
- **ARP poisoning** and **DNS spoofing/cache poisoning:** redirect traffic. Defence: Dynamic ARP Inspection, DNSSEC.
- **Malware, ransomware, phishing, social engineering:** compromise users and hosts. Defence: patching, EDR, training, MFA.
- **Port scanning / reconnaissance:** mapping open services before an attack. Defence: firewalls, IDS alerts.

## Example

```mermaid
sequenceDiagram
    participant V as Victim
    participant A as Attacker
    participant G as Gateway
    A->>V: fake ARP reply: gateway IP is at attacker's MAC
    A->>G: fake ARP reply: victim IP is at attacker's MAC
    V->>A: traffic meant for the gateway
    A->>G: forwards (and can read or modify) it
```
ARP poisoning turns the attacker into a man-in-the-middle on the local network.

## Interview Questions

> [!question]- What is a man-in-the-middle attack?
> An attacker secretly intercepts and possibly alters communication between two parties who believe they're talking directly to each other. TLS with proper certificate validation prevents it.

> [!question]- What is a SYN flood?
> A DoS attack that sends many TCP SYN packets (often with spoofed source IPs) without completing the handshake, filling the server's half-open connection table. SYN cookies and rate limiting mitigate it.

> [!question]- DoS vs DDoS?
> A DoS attack comes from one source; a DDoS attack comes from many distributed sources (often a botnet), which makes it much larger and harder to block by source address.

---
[[cn-096-aaa-framework|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-098-firewalls-and-types|Next →]]
