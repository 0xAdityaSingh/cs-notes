---
course: Computer Networks
module: 12
module_name: "Cryptography and Secure Protocols"
order: 108
title: "Diffie Hellman Key Exchange Method"
difficulty: Pro
tags: [cn, cn-module-12]
status: todo
---
# Diffie Hellman Key Exchange Method

<span class="badge pro">Pro</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 12: Cryptography and Secure Protocols</span>

> [!abstract] Concept
> **Diffie-Hellman (DH) key exchange** lets two parties agree on a **shared secret over a public channel** without ever sending the secret itself. Each side keeps a private number, sends a public value derived from it, and combines the other side's public value with its own private number. Both arrive at the same result, while an eavesdropper can't feasibly compute it.

## Key Points

- Public parameters: a large prime **p** and a generator **g**.
- Alice picks secret **a**, sends **A = g^a mod p**; Bob picks secret **b**, sends **B = g^b mod p**.
- Shared secret: Alice computes **B^a mod p**, Bob computes **A^b mod p**; both equal **g^(ab) mod p**.
- Security rests on the **discrete logarithm problem**.
- Plain DH has **no authentication** → vulnerable to man-in-the-middle unless the values are signed (as in TLS).
- Modern variant: **ECDHE** (elliptic curve, ephemeral keys) → **forward secrecy** in TLS 1.3.

## Example

Toy numbers (real systems use 2048-bit primes or elliptic curves): **p = 23, g = 5**, Alice's secret **a = 6**, Bob's secret **b = 15**.

| Step | Alice | Bob |
|---|---|---|
| Public value | A = 5^6 mod 23 = **8** | B = 5^15 mod 23 = **19** |
| Receives | 19 | 8 |
| Shared secret | 19^6 mod 23 = **2** | 8^15 mod 23 = **2** |

```mermaid
sequenceDiagram
    participant A as Alice (secret a = 6)
    participant B as Bob (secret b = 15)
    Note over A,B: public: p = 23, g = 5
    A->>B: A = 8
    B->>A: B = 19
    Note over A: 19^6 mod 23 = 2
    Note over B: 8^15 mod 23 = 2
```
An eavesdropper sees 23, 5, 8 and 19, but must solve a discrete log to get 2.

## Interview Questions

> [!question]- How does Diffie-Hellman key exchange work?
> Both sides agree on public p and g. Each picks a private exponent, sends g^private mod p, and raises the other's value to its own private exponent. Both get g^(ab) mod p, which is never transmitted.

> [!question]- Is Diffie-Hellman vulnerable to man-in-the-middle attacks?
> Yes, unauthenticated DH is. An attacker can run separate exchanges with each side. TLS prevents this by having the server sign its DH parameters with a certificate-backed key.

> [!question]- What does the E in ECDHE mean and why does it matter?
> Ephemeral: a fresh key pair is generated for each session and discarded afterwards, so compromising the server's long-term key later can't decrypt past sessions (forward secrecy).

---
[[cn-107-asymmetric-cryptography|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-109-hybrid-encryption|Next →]]
