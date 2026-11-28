---
course: Computer Networks
module: 12
module_name: "Cryptography and Secure Protocols"
order: 109
title: "Hybrid Encryption"
difficulty: Core
tags: [cn, cn-module-12]
status: todo
---
# Hybrid Encryption

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 12: Cryptography and Secure Protocols</span>

> [!abstract] Concept
> **Hybrid encryption** combines both worlds: **asymmetric crypto** (or Diffie-Hellman) establishes a random **symmetric session key**, and fast **symmetric encryption** protects the actual data. This is how TLS, PGP, SSH and most real systems work.

## Key Points

- Step 1: create or agree on a random session key (e.g. a 256-bit AES key).
- Step 2: protect it with asymmetric crypto: encrypt it with the receiver's public key (RSA, PGP style) or derive it with (EC)DH (TLS 1.3 style).
- Step 3: encrypt the bulk data with the session key using AES-GCM or ChaCha20-Poly1305.
- Gets public-key convenience (no pre-shared secret) **and** symmetric speed.
- Session keys are short-lived; a new one per connection limits the damage if one leaks.
- TLS 1.3 removed RSA key transport and uses only (EC)DHE.

## Example

```mermaid
flowchart LR
    K[Random session key] -->|encrypt with Bob's public key| EK[Encrypted session key]
    M[Large message] -->|AES-GCM with session key| EM[Encrypted message]
    EK --> B[Bob]
    EM --> B
    B -->|private key recovers session key, then decrypts message| P[Plaintext]
```

## Interview Questions

> [!question]- What is hybrid encryption?
> Using asymmetric cryptography to securely share or derive a symmetric session key, then using that symmetric key to encrypt the actual data.

> [!question]- Why do real protocols use hybrid encryption?
> Asymmetric crypto solves key distribution but is slow; symmetric crypto is fast but needs a shared key. Combining them gives both security and performance.

> [!question]- How does TLS 1.3 establish its session key?
> With ephemeral (EC)Diffie-Hellman: client and server exchange key shares, derive the same secret, and feed it into HKDF to produce the symmetric traffic keys. RSA key transport is no longer allowed.

---
[[cn-108-diffie-hellman-key-exchange-method|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-110-hash-functions|Next →]]
