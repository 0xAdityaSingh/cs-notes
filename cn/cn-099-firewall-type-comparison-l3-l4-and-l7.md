---
course: Computer Networks
module: 11
module_name: "Network Security"
order: 99
title: "Firewall Type Comparison - L3, L4, and L7"
difficulty: Core
tags: [cn, cn-module-11]
status: todo
---
# Firewall Type Comparison - L3, L4, and L7

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 11: Network Security</span>

> [!abstract] Concept
> Firewalls are often classified by the **OSI layer** they understand. **L3** firewalls filter on IP addresses and protocol. **L4** firewalls add ports and connection state. **L7** firewalls understand the **application protocol and content** (URLs, HTTP methods, SQL in parameters). Higher layers give finer control but cost more CPU and add latency.

## Key Points

- **L3:** source/destination IP, protocol number; very fast; can't distinguish services on the same host.
- **L4:** adds TCP/UDP ports and (if stateful) connection tracking; blocks by service; blind to content.
- **L7:** parses HTTP, DNS, TLS SNI, etc.; can block specific URLs, methods, file types, attack payloads.
- L7 often needs **TLS interception** to see encrypted content, which raises privacy and complexity issues.
- Typical design: L3/L4 at the perimeter for bulk filtering, L7 (WAF / NGFW) in front of critical apps.

## Example

| | L3 firewall | L4 firewall | L7 firewall |
|---|---|---|---|
| Looks at | IP addresses, protocol | + ports, TCP flags, state | + application data (URL, headers, payload) |
| Example rule | Block 203.0.113.0/24 | Allow TCP 443 only | Block `POST /admin` and SQL injection patterns |
| Speed | Fastest | Fast | Slowest |
| Context awareness | None | Connection | Application |
| Stops | Bad source networks | Unwanted services | App-level attacks (SQLi, XSS) |
| Examples | Router ACLs | iptables, cloud security groups | WAF, NGFW, reverse proxies |

## Interview Questions

> [!question]- What can an L7 firewall do that an L4 firewall can't?
> Inspect application content, e.g. block specific URLs, HTTP methods or malicious payloads like SQL injection, even when they arrive on an allowed port like 443.

> [!question]- Why not use L7 inspection everywhere?
> It's much more CPU-intensive, adds latency, needs protocol parsers, and often requires decrypting TLS traffic, so it's applied selectively.

> [!question]- Are cloud security groups L3/L4 or L7?
> L3/L4: they filter on IP ranges, protocols and ports (statefully), not on application content.

---
[[cn-098-firewalls-and-types|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-100-idps|Next →]]
