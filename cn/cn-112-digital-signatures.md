---
course: Computer Networks
module: 12
module_name: "Cryptography and Secure Protocols"
order: 112
title: "Digital Signatures"
difficulty: Core
tags: [cn, cn-module-12]
status: todo
---
# Digital Signatures

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 12: Cryptography and Secure Protocols</span>

> [!abstract] Concept
> A **digital signature** proves that a message came from the holder of a specific **private key** and hasn't been altered. The signer hashes the message and signs the hash with their private key; anyone can verify it with the matching **public key**. It provides **authentication, integrity and non-repudiation**.

## Key Points

- Sign: `signature = Sign(private_key, Hash(message))`.
- Verify: `Verify(public_key, Hash(message), signature)` → valid / invalid.
- Algorithms: **RSA-PSS**, **ECDSA**, **Ed25519**.
- Signing the hash (not the message) keeps it fast for large data.
- Used in TLS certificates and handshakes, code signing, software updates, JWT (RS256/ES256), Git commits, blockchains.
- A signature is only meaningful if you trust the public key → certificates and PKI.

## Example

```mermaid
sequenceDiagram
    participant S as Signer
    participant V as Verifier
    S->>S: h = SHA-256(message)
    S->>S: sig = Sign(private key, h)
    S->>V: message + sig
    V->>V: h2 = SHA-256(message)
    V->>V: Verify(public key, h2, sig)
    Note over V: valid only if message unchanged and signed by the private key
```

## Interview Questions

> [!question]- How does a digital signature work?
> The signer hashes the message and transforms the hash with their private key to produce the signature. The verifier hashes the received message and checks the signature against it using the signer's public key.

> [!question]- What security goals does a digital signature provide?
> Authentication (who signed), integrity (message unchanged) and non-repudiation (the signer can't deny signing, since only they hold the private key).

> [!question]- Encryption vs signing with key pairs?
> To encrypt, use the receiver's public key so only their private key can decrypt. To sign, use your own private key so anyone can verify with your public key.

---
[[cn-111-mac-and-hmac|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-113-certificate-authority-and-chain-of-trust|Next →]]
