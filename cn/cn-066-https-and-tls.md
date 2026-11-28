---
course: Computer Networks
module: 8
module_name: "Application Layer"
order: 66
title: "HTTPS and TLS"
difficulty: Core
tags: [cn, cn-module-8]
status: todo
---
# HTTPS and TLS

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 8: Application Layer</span>

> [!abstract] Concept
> **HTTPS** is HTTP sent over **TLS (Transport Layer Security)**. TLS gives three guarantees: **confidentiality** (traffic is encrypted), **integrity** (tampering is detected) and **authentication** (the server proves its identity with a **certificate** signed by a trusted Certificate Authority).

## Key Points

- Default port **443**; the URL scheme is `https://`.
- The **TLS handshake** negotiates the version and cipher suite, authenticates the server's certificate, and agrees on session keys.
- **Asymmetric crypto** (ECDHE key exchange, RSA/ECDSA signatures) during the handshake; **symmetric crypto** (AES-GCM, ChaCha20-Poly1305) for the data.
- **TLS 1.3:** 1-RTT handshake, forward secrecy mandatory, old insecure algorithms removed.
- **SNI** tells the server which hostname the client wants (enables many HTTPS sites per IP).
- **HSTS** header forces browsers to always use HTTPS for a site.
- SSL is the obsolete predecessor; all SSL versions and TLS 1.0/1.1 are deprecated.

## Example

```mermaid
sequenceDiagram
    participant C as Browser
    participant S as Server
    C->>S: ClientHello (versions, cipher suites, key share, SNI)
    S-->>C: ServerHello (chosen suite, key share)
    S-->>C: Certificate + CertificateVerify + Finished
    C->>C: Verify certificate chain and hostname
    C->>S: Finished
    Note over C,S: Both derive the same symmetric keys (ECDHE)
    C->>S: Encrypted HTTP request
    S-->>C: Encrypted HTTP response
```

## Interview Questions

> [!question]- What does HTTPS add to HTTP?
> Encryption, integrity protection and server authentication, provided by running HTTP over TLS.

> [!question]- Why does TLS use both asymmetric and symmetric encryption?
> Asymmetric crypto is slow but lets two parties agree on keys and verify identity without a shared secret. Symmetric crypto is fast, so it encrypts the actual data with the keys agreed during the handshake.

> [!question]- How does the browser know it's talking to the real server?
> The server presents a certificate binding its domain name to its public key, signed by a CA the browser trusts. The browser checks the chain, validity dates and hostname, and the server proves it holds the private key during the handshake.

---
[[cn-065-http-3-and-quic|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-067-cookies-sessions-and-tokens|Next →]]
