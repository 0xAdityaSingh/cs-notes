---
course: Computer Networks
module: 14
module_name: "Network Performance"
order: 143
title: "Load Balancing Algorithms"
difficulty: 
tags: [cn, cn-module-14]
status: todo
---
# Load Balancing Algorithms

<span class="badge topic">Computer Networks</span> <span class="badge topic">Module 14: Network Performance</span>

> [!abstract] Concept
> A **load balancing algorithm** decides **which backend** gets the next request. **Static** algorithms (round robin, weighted round robin, hashing) ignore current load. **Dynamic** algorithms (least connections, least response time, power of two choices) use live server state to avoid sending work to busy servers.

## Key Points

- **Round robin:** cycle through servers in order. Simple; assumes equal servers and equal requests.
- **Weighted round robin:** servers with higher weight get proportionally more requests.
- **Least connections:** send to the server with the fewest active connections. Good for long or uneven requests.
- **Least response time:** combine active connections and measured latency.
- **IP hash / consistent hashing:** the same client or key goes to the same server; consistent hashing moves only ~1/N of keys when servers change.
- **Random / power of two choices:** pick two servers at random and send to the less loaded one. Near-optimal and cheap.

## Example

**Smooth weighted round robin** (nginx) with weights A = 5, B = 1, C = 1 spreads A's turns out instead of sending five in a row:

| Request | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Server | A | A | B | A | C | A | A |

**Consistent hashing:** servers and keys are placed on a hash ring, and each key goes to the next server clockwise.

```mermaid
flowchart LR
    K1(["key: user42"]) -->|next clockwise| SA[Server A]
    K2(["key: user7"]) -->|next clockwise| SB[Server B]
    K3(["key: user99"]) -->|next clockwise| SC[Server C]
    SA --- SB --- SC --- SA
```
If Server B is removed, only the keys that mapped to B move (to C); A's keys stay put.

## Interview Questions

> [!question]- Round robin vs least connections?
> Round robin cycles through servers regardless of load, which is fine for uniform requests. Least connections sends each request to the server with the fewest active connections, which handles uneven request durations better.

> [!question]- Why use consistent hashing for load balancing?
> It maps keys to servers so that when a server is added or removed, only about 1/N of keys move. That's important for caches and sticky routing, where remapping everything would cause a storm of misses.

> [!question]- What is 'power of two choices'?
> Pick two servers at random and send the request to the one with fewer active requests. It avoids herding on one 'least loaded' server and gets close to optimal balance with very little state.

---
[[cn-142-l4-vs-l7-load-balancers|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-144-cdn-caching-and-lifestyle|Next →]]
