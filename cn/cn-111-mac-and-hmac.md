---
course: Computer Networks
module: 12
module_name: "Cryptography and Secure Protocols"
order: 111
title: "MAC and HMAC"
difficulty: Core
tags: [cn, cn-module-12]
status: todo
---
# MAC and HMAC

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 12: Cryptography and Secure Protocols</span>

> [!abstract] Concept
> A **Message Authentication Code (MAC)** is a short tag computed from a message and a **shared secret key**. The receiver recomputes the tag with the same key; if it matches, the message is **authentic and unmodified**. **HMAC** is the standard way to build a MAC from a hash function like SHA-256.

## Key Points

- A plain hash proves nothing about the sender: an attacker can change the message and recompute the hash. A MAC needs the key.
- **HMAC(K, m) = H((K ⊕ opad) ‖ H((K ⊕ ipad) ‖ m))**: the nested structure prevents length-extension attacks.
- Provides **integrity + authentication**, not confidentiality and not non-repudiation.
- Compare tags with **constant-time** comparison to avoid timing attacks.
- Used in API request signing (AWS SigV4), JWTs (HS256), webhooks, TLS 1.2 record MACs and HKDF.
- AEAD modes (GCM, Poly1305) build a MAC into encryption.

## Example

HMAC-SHA256 with key `secret-key`:

| Message | HMAC-SHA256 |
|---|---|
| `amount=100` | `af79dfa2956d28ca15dd2db0295e74ab6cb8c7fb6f392aadfb48758af4f04ddc` |
| `amount=900` | `f0d97ede90ab25ebe6c0173401a7bb4677a7a8c36b2f204a3ea52e4515624341` |

An attacker who changes 100 to 900 can't produce the matching tag without the key.

```python
import hmac, hashlib
tag = hmac.new(b"secret-key", b"amount=100", hashlib.sha256).hexdigest()
hmac.compare_digest(tag, received_tag)   # constant-time check
```

## Interview Questions

> [!question]- Difference between a hash and a MAC?
> A hash uses no key, so anyone can recompute it after altering the data. A MAC uses a secret key, so only key holders can produce a valid tag, giving authentication as well as integrity.

> [!question]- Why use HMAC instead of hash(key + message)?
> Simple constructions like SHA-256(key ‖ message) are vulnerable to length-extension attacks. HMAC's nested two-pass design is provably secure given a good hash.

> [!question]- MAC vs digital signature?
> A MAC uses a shared symmetric key, so it's fast but both parties can create tags (no non-repudiation). A signature uses a private key only the signer has and anyone can verify it with the public key.

---
[[cn-110-hash-functions|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-112-digital-signatures|Next →]]
