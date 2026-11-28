---
course: Computer Networks
module: 12
module_name: "Cryptography and Secure Protocols"
order: 104
title: "Security Goals of Cryptography"
difficulty: Basic
tags: [cn, cn-module-12]
status: todo
---
# Security Goals of Cryptography

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 12: Cryptography and Secure Protocols</span>

> [!abstract] Concept
> Cryptography aims to provide a few core **security goals**: **confidentiality** (only the right people can read the data), **integrity** (the data hasn't been changed), **authentication** (you know who you're talking to) and **non-repudiation** (a sender can't later deny sending a message). Each goal is met by a different cryptographic tool.

## Key Points

- **Confidentiality:** encryption (AES, ChaCha20).
- **Integrity:** hashes, MACs/HMACs, AEAD modes like AES-GCM.
- **Authentication:** MACs (shared key), digital signatures and certificates (public key).
- **Non-repudiation:** digital signatures, since only the private-key holder could have produced them. MACs can't provide it, because both sides share the key.
- **Availability** is part of the CIA triad but isn't something encryption provides.
- Real protocols (TLS) combine all of these in one handshake.

## Example

| Goal | Question it answers | Tool |
|---|---|---|
| Confidentiality | Can anyone else read it? | Symmetric / asymmetric encryption |
| Integrity | Was it modified? | Hash, MAC, AEAD |
| Authentication | Who sent it? | MAC, digital signature, certificate |
| Non-repudiation | Can the sender deny it? | Digital signature |

## Interview Questions

> [!question]- What are the main goals of cryptography?
> Confidentiality, integrity, authentication and non-repudiation.

> [!question]- Why can't a MAC provide non-repudiation?
> Both sender and receiver share the same key, so either could have produced the MAC. A third party can't tell who created it. A digital signature uses a private key only the signer holds.

> [!question]- Does encryption alone guarantee integrity?
> No. Without an integrity check, an attacker can flip ciphertext bits and change the decrypted plaintext undetected. That's why modern protocols use authenticated encryption (AEAD) or encrypt-then-MAC.

---
[[cn-103-introduction-of-cryptography|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-105-basic-cryptography-terms|Next →]]
