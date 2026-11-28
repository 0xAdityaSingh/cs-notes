---
course: Computer Networks
module: 12
module_name: "Cryptography and Secure Protocols"
order: 115
title: "Certificate Pinning"
difficulty: Core
tags: [cn, cn-module-12]
status: todo
---
# Certificate Pinning

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 12: Cryptography and Secure Protocols</span>

> [!abstract] Concept
> **Certificate pinning** makes an application accept only a **specific certificate or public key** (or a small set) for a server, instead of any certificate signed by any trusted CA. It blocks man-in-the-middle attacks that use a **misissued or attacker-installed CA certificate**, at the cost of operational risk if the pinned key changes.

## Key Points

- Pin types: the whole certificate, or (preferred) the **public key / SPKI hash**, which survives certificate renewal with the same key.
- Common in **mobile apps** and thick clients (Android Network Security Config, iOS, OkHttp `CertificatePinner`).
- Always ship **backup pins** (a spare key); a lost or rotated key without a backup bricks the app's connectivity.
- Browsers dropped HTTP Public Key Pinning (HPKP) because misconfiguration could lock users out; **Certificate Transparency** is the modern alternative.
- Pinning also breaks corporate TLS inspection proxies (sometimes intentionally).

## Example

```mermaid
flowchart TD
    A[App connects to api.example.com] --> B[Server presents certificate chain]
    B --> C{Chain valid up to a trusted CA?}
    C -->|No| X[Reject]
    C -->|Yes| D{Public key hash matches a pinned hash?}
    D -->|No| X
    D -->|Yes| OK[Proceed with TLS]
```

## Interview Questions

> [!question]- What is certificate pinning?
> Hard-coding the expected certificate or public key (hash) for a server in the client, so the connection is rejected if the server presents anything else, even if it's signed by a trusted CA.

> [!question]- What attack does pinning prevent?
> Man-in-the-middle attacks using a fraudulent certificate from a compromised or rogue CA, or a CA certificate installed on the device by an attacker or proxy.

> [!question]- What are the risks of pinning?
> If the server's key is rotated or lost and the app has no matching backup pin, clients can no longer connect until they're updated. That's why browsers abandoned HPKP.

---
[[cn-114-public-key-infrastructure|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-116-tls-and-ssl|Next →]]
