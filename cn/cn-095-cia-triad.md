---
course: Computer Networks
module: 11
module_name: "Network Security"
order: 95
title: "CIA Triad"
difficulty: Basic
tags: [cn, cn-module-11]
status: todo
---
# CIA Triad

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 11: Network Security</span>

> [!abstract] Concept
> The **CIA triad** is the core model of information security: **Confidentiality** (only authorised parties can read data), **Integrity** (data isn't altered without detection) and **Availability** (systems and data are accessible when needed). Every security control and every attack can be mapped to one or more of these three goals.

## Key Points

- **Confidentiality:** encryption (TLS, disk encryption), access control, data classification. Attacked by eavesdropping, data leaks.
- **Integrity:** hashes, MACs/HMACs, digital signatures, checksums, version control. Attacked by tampering, MITM modification.
- **Availability:** redundancy, load balancing, backups, DDoS protection, patching. Attacked by DoS/DDoS, ransomware, hardware failure.
- The three often conflict: tighter confidentiality controls can reduce availability.
- Extended models add **authenticity** and **non-repudiation** (Parkerian hexad adds possession and utility).

## Example

| Goal | Question it answers | Controls | Example attack |
|---|---|---|---|
| Confidentiality | Can only the right people read it? | Encryption, access control | Sniffing Wi-Fi traffic |
| Integrity | Has it been changed? | Hashes, HMAC, signatures | Altering a bank transfer amount |
| Availability | Can users reach it when needed? | Redundancy, backups, DDoS mitigation | DDoS flooding a website |

## Interview Questions

> [!question]- What is the CIA triad?
> Confidentiality, integrity and availability: the three core goals of information security.

> [!question]- Which part of the CIA triad does a DDoS attack target?
> Availability: it overwhelms the service so legitimate users can't reach it.

> [!question]- How is integrity ensured in network communication?
> With cryptographic hashes combined with keys (MACs/HMACs) or digital signatures, so any modification of the data in transit is detected.

---
[[cn-094-why-network-security|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-096-aaa-framework|Next →]]
