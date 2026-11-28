---
course: Computer Networks
module: 12
module_name: "Cryptography and Secure Protocols"
order: 110
title: "Hash Functions"
difficulty: Core
tags: [cn, cn-module-12]
status: todo
---
# Hash Functions

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 12: Cryptography and Secure Protocols</span>

> [!abstract] Concept
> A **cryptographic hash function** maps data of any size to a **fixed-size digest** (e.g. 256 bits for SHA-256). It's **one-way**, deterministic, and a tiny change in the input completely changes the output. Hashes check integrity, store passwords (with salts and slow algorithms), and underpin signatures, HMACs and blockchains.

## Key Points

- **Pre-image resistance:** given a hash, you can't find an input that produces it.
- **Second pre-image resistance:** given an input, you can't find another with the same hash.
- **Collision resistance:** you can't find any two inputs with the same hash.
- **Avalanche effect:** changing one bit changes about half the output bits.
- Secure: **SHA-256, SHA-3, BLAKE2/3**. Broken for security: **MD5, SHA-1** (collisions found).
- Passwords need **slow, salted** hashes: bcrypt, scrypt, Argon2. Not plain SHA-256.

## Example

One letter changes, and the SHA-256 digest is completely different:

| Input | SHA-256 |
|---|---|
| `hello` | `2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824` |
| `hellp` | `fdd7585e08c4e2afd71dcabdb4636c89d557a3f42db9e2040c8bbd1708aa4ce7` |

```python
import hashlib
hashlib.sha256(b"hello").hexdigest()
```

## Interview Questions

> [!question]- What properties must a cryptographic hash function have?
> Deterministic, fixed-size output, fast to compute, pre-image resistance, second pre-image resistance, collision resistance and the avalanche effect.

> [!question]- Why are MD5 and SHA-1 considered broken?
> Practical collision attacks exist: attackers can create two different inputs with the same hash, which breaks signatures and certificates relying on them.

> [!question]- Why not store passwords as SHA-256 hashes?
> SHA-256 is designed to be fast, so attackers can try billions of guesses per second. Use a salted, deliberately slow function like bcrypt, scrypt or Argon2.

---
[[cn-109-hybrid-encryption|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-111-mac-and-hmac|Next →]]
