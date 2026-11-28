---
course: Computer Networks
module: 9
module_name: "NAT and Internet Edge Networking"
order: 80
title: "DNSSEC"
difficulty: Pro
tags: [cn, cn-module-9]
status: todo
---
# DNSSEC

<span class="badge pro">Pro</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 9: NAT and Internet Edge Networking</span>

> [!abstract] Concept
> **DNSSEC (DNS Security Extensions)** adds **digital signatures** to DNS records so resolvers can verify that answers really come from the zone owner and weren't modified. Trust is built as a **chain** from the **root zone** down: each parent vouches for its child's key.

## Key Points

- **RRSIG:** signature over a set of records. **DNSKEY:** the zone's public keys.
- **ZSK** (zone-signing key) signs records; **KSK** (key-signing key) signs the DNSKEY set.
- **DS** record in the parent zone holds a hash of the child's KSK → links the chain.
- **Trust anchor:** resolvers ship with the root zone's KSK.
- **NSEC / NSEC3:** authenticated proof that a name doesn't exist.
- Provides **authenticity and integrity only, not confidentiality**; larger responses, key management complexity, partial adoption.

## Example

```mermaid
flowchart TD
    T["Trust anchor: root KSK (built into resolvers)"] --> R["Root zone DNSKEY + DS for .com"]
    R --> C[".com zone DNSKEY + DS for example.com"]
    C --> E["example.com DNSKEY"]
    E --> S["RRSIG over www.example.com A record"]
```
A validating resolver checks each signature from the root down. If any link fails, it returns SERVFAIL instead of a possibly forged answer.

## Interview Questions

> [!question]- What does DNSSEC protect against?
> Forged or modified DNS answers, such as cache poisoning, by letting resolvers verify signatures on records back to a trusted root key.

> [!question]- What is the role of the DS record?
> It's published in the parent zone and contains a hash of the child zone's key-signing key, linking the child into the chain of trust.

> [!question]- Does DNSSEC encrypt DNS traffic?
> No. It only provides authentication and integrity. DoH or DoT are needed for confidentiality.

---
[[cn-079-dns-security|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-081-dynamic-host-configuration-protocol-dhcp|Next →]]
