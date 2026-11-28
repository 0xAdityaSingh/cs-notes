---
course: Computer Networks
module: 12
module_name: "Cryptography and Secure Protocols"
order: 107
title: "Asymmetric Cryptography"
difficulty: Core
tags: [cn, cn-module-12]
status: todo
---
# Asymmetric Cryptography

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 12: Cryptography and Secure Protocols</span>

> [!abstract] Concept
> **Asymmetric (public-key) cryptography** uses a **key pair**: a **public key** anyone can have and a **private key** kept secret. Data encrypted with the public key can only be decrypted with the private key, and anything **signed** with the private key can be verified with the public key. It solves key distribution, but it's slow, so it's used for key exchange and signatures, not bulk data.

## Key Points

- Algorithms: **RSA** (factoring), **ECC** (elliptic curves: ECDSA, Ed25519, ECDH), Diffie-Hellman.
- **Encrypt to the receiver's public key** → only the receiver can decrypt (confidentiality).
- **Sign with your own private key** → anyone can verify with your public key (authentication, non-repudiation).
- ECC gives equal security with much smaller keys: 256-bit ECC ≈ 3072-bit RSA.
- Only **2n keys** for n users (one pair each).
- Problem: how do you know a public key really belongs to someone? → **certificates and PKI**.

## Example

```mermaid
sequenceDiagram
    participant A as Alice
    participant B as Bob
    B->>A: Bob's public key
    A->>A: encrypt message with Bob's public key
    A->>B: ciphertext
    B->>B: decrypt with Bob's private key
```

## Interview Questions

> [!question]- How does asymmetric encryption work?
> Each party has a public key and a private key. Data encrypted with someone's public key can only be decrypted with their private key; a signature made with a private key can be verified by anyone with the public key.

> [!question]- Why not use RSA to encrypt all traffic?
> Public-key operations are orders of magnitude slower than symmetric ciphers and RSA can only encrypt small payloads, so it's used to exchange or protect symmetric keys instead (hybrid encryption).

> [!question]- Why is ECC preferred over RSA today?
> It provides the same security with much smaller keys, giving faster computation, smaller certificates and less bandwidth (e.g. 256-bit ECC vs 3072-bit RSA).

---
[[cn-106-symmetric-encryption|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-108-diffie-hellman-key-exchange-method|Next →]]
