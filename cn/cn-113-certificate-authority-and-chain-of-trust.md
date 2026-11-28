---
course: Computer Networks
module: 12
module_name: "Cryptography and Secure Protocols"
order: 113
title: "Certificate Authority and Chain of Trust"
difficulty: Core
tags: [cn, cn-module-12]
status: todo
---
# Certificate Authority and Chain of Trust

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 12: Cryptography and Secure Protocols</span>

> [!abstract] Concept
> A **Certificate Authority (CA)** is a trusted organisation that **vouches that a public key belongs to a domain or entity** by signing a **digital certificate** (X.509). Browsers trust a small set of **root CAs** built into the OS or browser, and trust flows down a **chain of trust**: root CA → intermediate CA → server (leaf) certificate.

## Key Points

- A certificate contains: subject (domain), public key, issuer, validity dates, serial number, extensions (SAN, key usage) and the **CA's signature**.
- **Root CA** keys are kept offline; **intermediate CAs** issue day-to-day certificates.
- The server sends its leaf certificate plus intermediates; the client builds the chain up to a trusted root.
- Each link is verified by checking the signature with the issuer's public key, plus validity dates, hostname and revocation.
- Validation levels: **DV** (domain control only), **OV**, **EV**.
- Let's Encrypt issues free DV certificates automatically with ACME; lifetimes are short (90 days).

## Example

```mermaid
flowchart TD
    R["Root CA (in browser/OS trust store)"] -->|signs| I[Intermediate CA]
    I -->|signs| L["Leaf certificate: example.com"]
    L --> S[Server presents leaf + intermediate]
    S --> C{Client verifies each signature up to a trusted root}
```

## Interview Questions

> [!question]- What is a Certificate Authority?
> A trusted third party that verifies an entity's identity (e.g. domain control) and issues a certificate binding that identity to a public key, signed with the CA's private key.

> [!question]- What is a chain of trust?
> A sequence of certificates where each is signed by the next one up (leaf → intermediate → root). The client trusts the leaf because it can verify every signature up to a root in its trust store.

> [!question]- Why do CAs use intermediate certificates?
> So the root key can stay offline and protected. If an intermediate is compromised it can be revoked without replacing the root in every browser and OS.

---
[[cn-112-digital-signatures|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-114-public-key-infrastructure|Next →]]
