---
course: Computer Networks
module: 9
module_name: "NAT and Internet Edge Networking"
order: 78
title: "DNS Record Types"
difficulty: Core
tags: [cn, cn-module-9]
status: todo
---
# DNS Record Types

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 9: NAT and Internet Edge Networking</span>

> [!abstract] Concept
> A DNS zone is made of **resource records**, each with a **name, type, TTL and value**. The record type says what kind of data it holds: an IPv4 address, an IPv6 address, an alias, the mail server, the authoritative name servers, arbitrary text, and more.

## Key Points

- **A:** name → IPv4 address. **AAAA:** name → IPv6 address.
- **CNAME:** alias to another name (can't coexist with other records at the same name, so not at the zone apex).
- **MX:** mail servers for the domain, with priorities (lower = preferred).
- **NS:** authoritative name servers for the zone. **SOA:** zone metadata (primary server, admin, serial, timers).
- **TXT:** free text (SPF, DKIM, domain verification). **PTR:** IP → name (reverse DNS).
- **SRV:** service location (host + port), **CAA:** which CAs may issue certificates, **HTTPS/SVCB:** connection hints (e.g. HTTP/3 support).

## Example

```bash
$ dig example.com MX +short
10 mail1.example.com.
20 mail2.example.com.
```

| Type | Example value | Purpose |
|---|---|---|
| A | `www → 93.184.216.34` | IPv4 address |
| AAAA | `www → 2606:2800:220:1::` | IPv6 address |
| CNAME | `shop → shops.myplatform.com` | Alias |
| MX | `10 mail1.example.com` | Mail routing |
| NS | `ns1.example.com` | Delegation |
| TXT | `v=spf1 include:_spf.google.com ~all` | SPF, verification |
| PTR | `34.216.184.93.in-addr.arpa → www.example.com` | Reverse lookup |
| CAA | `0 issue "letsencrypt.org"` | Allowed certificate authorities |

## Interview Questions

> [!question]- A record vs CNAME record?
> An A record maps a name directly to an IPv4 address. A CNAME maps a name to another name, and the resolver then looks up that name's records.

> [!question]- Why can't you put a CNAME at the zone apex (example.com)?
> The apex must have SOA and NS records, and a CNAME can't coexist with any other record at the same name. Providers offer ALIAS/ANAME flattening as a workaround.

> [!question]- What is an MX record's priority?
> A number that orders mail servers; senders try the lowest value first and fall back to higher values if it fails.

---
[[cn-077-dns|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-079-dns-security|Next →]]
