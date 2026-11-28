---
course: Computer Networks
module: 11
module_name: "Network Security"
order: 102
title: "Zero Trust Architecture"
difficulty: Core
tags: [cn, cn-module-11]
status: todo
---
# Zero Trust Architecture

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 11: Network Security</span>

> [!abstract] Concept
> **Zero Trust Architecture** drops the idea of a trusted internal network. Instead of "trust anything inside the perimeter", it follows **"never trust, always verify"**: every request is **authenticated, authorized and encrypted**, based on user identity, device health and context, no matter where it comes from. Access is granted per application with **least privilege**.

## Key Points

- Motivation: cloud apps, remote work and BYOD erased the perimeter; once inside a VPN, attackers could move laterally.
- **Verify explicitly:** strong identity (SSO + MFA) and device posture checks on every access.
- **Least privilege:** access only to the specific application, for the minimum time needed.
- **Assume breach:** **micro-segmentation**, encryption everywhere (mTLS), continuous monitoring.
- Components: identity provider, **Policy Decision Point** and **Policy Enforcement Point** (e.g. identity-aware proxy), device management.
- Examples: Google BeyondCorp, ZTNA products (Zscaler, Cloudflare Access); NIST SP 800-207 defines the model.

## Example

```mermaid
flowchart LR
    U[User + device] --> PEP["Policy Enforcement Point (identity-aware proxy)"]
    PEP --> PDP{"Policy Decision Point: identity? MFA? device healthy? context?"}
    PDP -->|allow this app only| APP[Application A]
    PDP -->|deny| X[Blocked]
```

## Interview Questions

> [!question]- What is zero trust?
> A security model that trusts no user or device by default, inside or outside the network, and verifies every access request based on identity, device state and context, granting least-privilege access per application.

> [!question]- How does zero trust differ from a VPN-based perimeter model?
> A VPN authenticates once and then gives broad network access, so a compromised device can move laterally. Zero trust authorizes each request to each application individually and continuously.

> [!question]- What is micro-segmentation?
> Dividing the network into small isolated segments, down to individual workloads, with policies controlling traffic between them, so a breach in one segment can't spread easily.

---
[[cn-101-vpns|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-103-introduction-of-cryptography|Next →]]
