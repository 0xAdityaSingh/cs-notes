---
course: Computer Networks
module: 12
module_name: "Cryptography and Secure Protocols"
order: 116
title: "TLS and SSL"
difficulty: Core
tags: [cn, cn-module-12]
status: todo
---
# TLS and SSL

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 12: Cryptography and Secure Protocols</span>

> [!abstract] Concept
> **TLS (Transport Layer Security)** is the protocol that secures most internet traffic (HTTPS, secure email, many APIs). It provides **encryption, integrity and server (optionally client) authentication** on top of TCP. **SSL** is its predecessor; all SSL versions and TLS 1.0/1.1 are **deprecated and insecure**. Today you should use **TLS 1.3**, with TLS 1.2 as the fallback.

## Key Points

- History: SSL 2.0/3.0 (broken, e.g. POODLE) → TLS 1.0/1.1 (deprecated 2021) → **TLS 1.2** (2008) → **TLS 1.3** (2018).
- Two parts: the **handshake** (negotiate version and cipher, authenticate, derive keys) and the **record protocol** (encrypt and authenticate data).
- TLS 1.3: 1-RTT handshake (0-RTT resumption), only AEAD ciphers, only (EC)DHE key exchange → mandatory forward secrecy.
- Removed in 1.3: RSA key transport, static DH, CBC, RC4, SHA-1, compression, renegotiation.
- People still say 'SSL certificate', but the certificates are used with TLS.
- **mTLS:** both client and server present certificates (common between microservices).

## Example

| | TLS 1.2 | TLS 1.3 |
|---|---|---|
| Full handshake | 2 RTT | **1 RTT** (0-RTT on resumption) |
| Key exchange | RSA or (EC)DHE | **(EC)DHE only** |
| Forward secrecy | Optional | **Always** |
| Ciphers | Many, some weak (CBC, RC4) | **AEAD only** (AES-GCM, ChaCha20-Poly1305) |
| Certificate encrypted? | No | **Yes** |

## Interview Questions

> [!question]- Difference between SSL and TLS?
> TLS is the standardised successor to SSL. All SSL versions are broken and disabled; current deployments use TLS 1.2 or 1.3, even though the term 'SSL' is still used loosely.

> [!question]- What does TLS provide?
> Confidentiality (symmetric encryption), integrity (AEAD/MAC), and authentication of the server (and optionally the client) via certificates, on top of a reliable transport like TCP.

> [!question]- Why is TLS 1.3 faster than TLS 1.2?
> The client sends its key share in the first message, so the handshake completes in one round trip instead of two, and resumed sessions can send data with 0-RTT.

---
[[cn-115-certificate-pinning|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-117-tls-handshake-and-forward-secrecy|Next →]]
