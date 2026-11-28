---
course: Computer Networks
module: 12
module_name: "Cryptography and Secure Protocols"
order: 117
title: "TLS Handshake and Forward Secrecy"
difficulty: Pro
tags: [cn, cn-module-12]
status: todo
---
# TLS Handshake and Forward Secrecy

<span class="badge pro">Pro</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 12: Cryptography and Secure Protocols</span>

> [!abstract] Concept
> The **TLS 1.3 handshake** negotiates parameters, authenticates the server and derives session keys in **one round trip**. The client sends its supported ciphers and an **ephemeral (EC)DH key share**; the server replies with its key share, certificate and a signature over the handshake. **Forward secrecy** comes from the ephemeral keys: even if the server's long-term private key leaks later, past sessions can't be decrypted.

## Key Points

- **ClientHello:** supported versions, cipher suites, random, **key_share** (e.g. X25519 public value), SNI.
- **ServerHello:** chosen cipher, server key_share → both compute the shared secret → handshake keys via **HKDF**.
- Encrypted from here: **EncryptedExtensions, Certificate, CertificateVerify** (signature over the transcript), **Finished**.
- Client verifies the certificate chain and the signature, then sends **Finished**; application data flows.
- **Forward secrecy:** session keys come from ephemeral DH secrets that are discarded; the long-term key only signs.
- **0-RTT** resumption sends data immediately with a pre-shared key, but that early data can be **replayed**, so use it only for idempotent requests.

## Example

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: ClientHello (ciphers, key_share, SNI)
    Note over S: derive shared secret from both key shares
    S->>C: ServerHello (chosen cipher, key_share)
    S->>C: {EncryptedExtensions, Certificate, CertificateVerify, Finished}
    Note over C: verify certificate chain and signature, derive keys
    C->>S: {Finished}
    C->>S: {Application data}
    S->>C: {Application data}
```
Messages in braces are encrypted with handshake or traffic keys.

## Interview Questions

> [!question]- Walk through the TLS 1.3 handshake.
> The client sends ClientHello with ciphers and an ephemeral key share. The server replies with ServerHello and its key share; both derive handshake keys. The server then sends encrypted extensions, its certificate, a CertificateVerify signature and Finished. The client verifies them and sends Finished, and both switch to application traffic keys, all in one round trip.

> [!question]- What is forward secrecy?
> A property where compromising a server's long-term private key doesn't allow decryption of previously recorded sessions, because each session's keys came from ephemeral Diffie-Hellman values that were discarded.

> [!question]- What is the risk of TLS 1.3 0-RTT data?
> Early data isn't protected against replay: an attacker can resend it. Servers should only accept idempotent requests (like GET) in 0-RTT.

---
[[cn-116-tls-and-ssl|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-118-wireless-networking-introduction|Next →]]
