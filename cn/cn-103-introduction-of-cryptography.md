---
course: Computer Networks
module: 12
module_name: "Cryptography and Secure Protocols"
order: 103
title: "Introduction of Cryptography"
difficulty: Basic
tags: [cn, cn-module-12]
status: todo
---
# Introduction of Cryptography

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 12: Cryptography and Secure Protocols</span>

> [!abstract] Concept
> **Cryptography** is the science of protecting information by transforming it so that only the intended parties can read or verify it. On a network, data passes through routers, Wi-Fi access points and ISPs you don't control, so anyone on the path could read or alter it. Cryptography lets two parties communicate securely over an **insecure channel**.

## Key Points

- **Plaintext** is the readable message; **ciphertext** is the scrambled version sent over the network.
- An **algorithm (cipher)** is public; security rests on the secrecy of the **key** (Kerckhoffs's principle).
- Two families: **symmetric** (one shared key) and **asymmetric** (public/private key pair).
- Supporting primitives: **hash functions**, **MACs**, **digital signatures**, **certificates**.
- Used everywhere: HTTPS (TLS), SSH, VPNs (IPsec, WireGuard), Wi-Fi (WPA2/WPA3), disk encryption, messaging apps.
- Modern crypto relies on problems that are computationally hard (factoring, discrete logarithms, elliptic curves), not on hiding the method.

## Example

```mermaid
flowchart LR
    A[Alice: plaintext] -->|encrypt with key| C[Ciphertext]
    C -->|insecure network| E{{Eavesdropper sees only ciphertext}}
    C -->|decrypt with key| B[Bob: plaintext]
```

## Interview Questions

> [!question]- What is cryptography and why is it needed in networking?
> It's the practice of transforming data so only authorised parties can read or verify it. Networks pass data through many untrusted devices, so without encryption and integrity checks anyone on the path could read or modify traffic.

> [!question]- What is Kerckhoffs's principle?
> A cryptosystem should stay secure even if everything about it except the key is public. Security must depend on the key, not on keeping the algorithm secret.

> [!question]- Name the two main families of encryption.
> Symmetric encryption (the same secret key encrypts and decrypts) and asymmetric encryption (a public key and a mathematically linked private key).

---
[[cn-102-zero-trust-architecture|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-104-security-goals-of-cryptography|Next →]]
