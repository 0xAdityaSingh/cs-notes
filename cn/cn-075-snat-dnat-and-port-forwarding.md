---
course: Computer Networks
module: 9
module_name: "NAT and Internet Edge Networking"
order: 75
title: "SNAT, DNAT and Port Forwarding"
difficulty: Core
tags: [cn, cn-module-9]
status: todo
---
# SNAT, DNAT and Port Forwarding

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 9: NAT and Internet Edge Networking</span>

> [!abstract] Concept
> **SNAT (Source NAT)** rewrites the **source** address of outgoing packets, which lets private hosts reach the internet. **DNAT (Destination NAT)** rewrites the **destination** address of incoming packets, which lets the outside world reach an internal server. **Port forwarding** is a common DNAT rule: traffic hitting a public port is forwarded to a specific private IP and port.

## Key Points

- SNAT happens **after routing** on the way out (POSTROUTING in Linux iptables); masquerade is SNAT with a dynamic public IP.
- DNAT happens **before routing** on the way in (PREROUTING), so the packet is routed to the new destination.
- Port forwarding example: public `203.0.113.5:8080` → private `192.168.1.20:80`.
- Load balancers and Kubernetes services use DNAT to send traffic to backend pods.
- Exposing a port forward exposes that internal service to the internet, so secure it.
- **UPnP / NAT-PMP** let apps open forwards automatically (convenient, but a security risk).

## Example

```bash
# SNAT (masquerade): LAN hosts share the router's public IP
iptables -t nat -A POSTROUTING -o eth0 -j MASQUERADE

# DNAT / port forward: public port 8080 -> internal web server port 80
iptables -t nat -A PREROUTING -i eth0 -p tcp --dport 8080 -j DNAT --to-destination 192.168.1.20:80
```

```mermaid
sequenceDiagram
    participant U as Internet user
    participant R as Router 203.0.113.5
    participant S as Server 192.168.1.20
    U->>R: dst 203.0.113.5:8080
    R->>R: DNAT rule: rewrite dst to 192.168.1.20:80
    R->>S: dst 192.168.1.20:80
    S-->>R: reply from 192.168.1.20:80
    R-->>U: src rewritten back to 203.0.113.5:8080
```

## Interview Questions

> [!question]- SNAT vs DNAT?
> SNAT changes the source address of packets leaving the network so internal hosts can reach outside. DNAT changes the destination address of packets entering the network so outside clients can reach internal hosts.

> [!question]- What is port forwarding?
> A DNAT rule that sends traffic arriving on a specific public IP and port to a particular internal IP and port, so an internal service can be reached from outside.

> [!question]- Where in the packet path are SNAT and DNAT applied in Linux?
> DNAT in PREROUTING, before the routing decision, so the packet routes to its new destination. SNAT in POSTROUTING, after routing, just before the packet leaves.

---
[[cn-074-types-of-nat|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-076-nat-limitations|Next →]]
