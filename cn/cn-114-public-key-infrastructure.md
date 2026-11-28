---
course: Computer Networks
module: 12
module_name: "Cryptography and Secure Protocols"
order: 114
title: "Public Key Infrastructure"
difficulty: Core
tags: [cn, cn-module-12]
status: todo
---
# Public Key Infrastructure

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 12: Cryptography and Secure Protocols</span>

> [!abstract] Concept
> **Public Key Infrastructure (PKI)** is the whole system of **people, policies, software and hardware** that creates, distributes, validates, renews and **revokes** digital certificates. It's what makes public keys trustworthy at internet scale.

## Key Points

- Components: **CA**, **Registration Authority (RA)** (verifies identities), **certificate repository**, **revocation services**, **trust stores**.
- Lifecycle: key generation → **CSR** (certificate signing request) → validation → issuance → use → renewal or **revocation**.
- Revocation: **CRLs** (published lists) and **OCSP** (online status check); **OCSP stapling** lets the server attach a fresh status.
- **Certificate Transparency (CT):** public append-only logs of every issued certificate, used to detect misissued certificates.
- Private PKIs secure internal services, mTLS between microservices, VPNs and device identity.
- Weak points: compromised CAs, slow revocation checking, expired certificates causing outages.

## Example

```mermaid
flowchart LR
    K[Generate key pair] --> CSR[Create CSR]
    CSR --> RA[RA / CA validates identity]
    RA --> CERT[CA issues signed certificate]
    CERT --> USE[Server uses certificate]
    USE --> REN{Expiring or compromised?}
    REN -->|expiring| CSR
    REN -->|compromised| REV["Revoke: CRL / OCSP"]
```

## Interview Questions

> [!question]- What is PKI?
> The framework of CAs, registration authorities, policies, repositories and revocation services that issues and manages digital certificates so public keys can be trusted.

> [!question]- What is a CSR?
> A Certificate Signing Request: a message containing the applicant's public key and identity details, signed with their private key, which the CA uses to issue a certificate.

> [!question]- CRL vs OCSP?
> A CRL is a periodically published list of revoked serial numbers that clients download. OCSP lets a client ask a responder about one certificate's status in real time; OCSP stapling has the server provide a signed, recent OCSP response itself.

---
[[cn-113-certificate-authority-and-chain-of-trust|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-115-certificate-pinning|Next →]]
