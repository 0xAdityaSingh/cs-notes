---
course: Computer Networks
module: 12
module_name: "Cryptography and Secure Protocols"
order: 106
title: "Symmetric Encryption"
difficulty: Core
tags: [cn, cn-module-12]
status: todo
---
# Symmetric Encryption

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 12: Cryptography and Secure Protocols</span>

> [!abstract] Concept
> **Symmetric encryption** uses the **same secret key** to encrypt and decrypt. It's **fast** and handles bulk data, which is why it carries almost all real traffic (HTTPS, VPNs, disk encryption). Its big problem is **key distribution**: both sides need the same key without an eavesdropper getting it.

## Key Points

- Algorithms: **AES** (128/256-bit keys, the standard), **ChaCha20** (fast in software, common on mobile). DES and 3DES are obsolete.
- Block cipher **modes**: ECB (insecure, leaks patterns), CBC (older), **GCM** (authenticated, used in TLS 1.3), CTR.
- **AEAD** (AES-GCM, ChaCha20-Poly1305) gives confidentiality and integrity together.
- Number of keys for n users to talk pairwise: **n(n − 1)/2**. 100 users need 4,950 keys.
- Hundreds to thousands of times faster than RSA.
- Key exchange is solved with asymmetric crypto or Diffie-Hellman → **hybrid encryption**.

## Example

```python
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os

key = AESGCM.generate_key(bit_length=256)
nonce = os.urandom(12)                      # never reuse with the same key
ct = AESGCM(key).encrypt(nonce, b"transfer 100", b"header")
pt = AESGCM(key).decrypt(nonce, ct, b"header")   # raises if tampered
```

## Interview Questions

> [!question]- What is symmetric encryption? Give examples.
> Encryption where the same key is used to encrypt and decrypt. Examples: AES, ChaCha20 (and the obsolete DES/3DES).

> [!question]- What's the main problem with symmetric encryption?
> Key distribution: both parties must share the key securely in advance, and the number of keys grows as n(n − 1)/2 for pairwise communication.

> [!question]- Why is ECB mode insecure?
> It encrypts identical plaintext blocks to identical ciphertext blocks, so patterns in the data remain visible (the famous 'ECB penguin' image).

---
[[cn-105-basic-cryptography-terms|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-107-asymmetric-cryptography|Next →]]
