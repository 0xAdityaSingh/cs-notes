---
course: Computer Networks
module: 12
module_name: "Cryptography and Secure Protocols"
order: 105
title: "Basic Cryptography Terms"
difficulty: Basic
tags: [cn, cn-module-12]
status: todo
---
# Basic Cryptography Terms

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 12: Cryptography and Secure Protocols</span>

> [!abstract] Concept
> A small vocabulary covers most cryptography discussions: **plaintext**, **ciphertext**, **key**, **cipher**, **encryption**, **decryption**, **nonce/IV**, **salt**, **key space** and **cryptanalysis**. Knowing them precisely makes protocol explanations much easier.

## Key Points

- **Cipher:** the algorithm that encrypts and decrypts. **Block ciphers** (AES) work on fixed-size blocks; **stream ciphers** (ChaCha20) on a keystream.
- **Key:** secret input to the cipher; **key length** sets the key space (AES-128 has 2^128 keys).
- **Nonce / IV:** a value used once per message so the same plaintext doesn't produce the same ciphertext. Must never repeat with the same key in GCM or ChaCha20.
- **Salt:** random value added before hashing passwords, so identical passwords hash differently and precomputed (rainbow) tables fail.
- **Cryptanalysis:** breaking ciphers; **brute force** tries every key.
- **Encoding (Base64) is not encryption:** anyone can reverse it, no key involved.

## Example

```mermaid
flowchart LR
    P[Plaintext] --> E["Encrypt (cipher + key + nonce)"]
    E --> C[Ciphertext]
    C --> D["Decrypt (cipher + key + nonce)"]
    D --> P2[Plaintext]
```

## Interview Questions

> [!question]- Difference between encoding, encryption and hashing?
> Encoding (Base64, URL encoding) changes representation and is reversible by anyone. Encryption is reversible only with the key. Hashing is one-way: it produces a fixed-size digest that can't be reversed.

> [!question]- What is a nonce or IV and why must it not repeat?
> A per-message unique value fed to the cipher so identical plaintexts produce different ciphertexts. Reusing a nonce with the same key in modes like AES-GCM leaks plaintext relationships and can break authentication.

> [!question]- What is a salt?
> A random value stored with a password hash and mixed in before hashing, so identical passwords get different hashes and precomputed rainbow-table attacks become useless.

---
[[cn-104-security-goals-of-cryptography|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-106-symmetric-encryption|Next →]]
