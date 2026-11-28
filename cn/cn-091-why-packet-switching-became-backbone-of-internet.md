---
course: Computer Networks
module: 10
module_name: "Switching Techniques"
order: 91
title: "Why Packet Switching became backbone of Internet"
difficulty: Core
tags: [cn, cn-module-10]
status: todo
---
# Why Packet Switching became backbone of Internet

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 10: Switching Techniques</span>

> [!abstract] Concept
> Packet switching became the Internet's backbone because data traffic is **bursty**: users send in short bursts with long idle gaps. Sharing links on demand lets the network carry **many times more users** than reserving circuits, and the datagram model makes the network **simple, robust and easy to grow**. Reliability and ordering moved to the end hosts (the **end-to-end principle**).

## Key Points

- **Efficiency:** statistical multiplexing fills idle capacity with other users' packets.
- **Robustness:** no per-connection state in the core; traffic routes around failures (a design goal of ARPANET).
- **Scalability:** routers only need forwarding tables, not per-call state; new networks plug in easily.
- **Flexibility:** any application (web, video, games, voice) runs over the same packet service.
- **Cost:** cheap shared infrastructure instead of dedicated circuits.
- Downsides (jitter, loss) are handled with TCP, buffering, QoS and over-provisioning.

## Example

**Classic numerical:** a 1 Mbps link; each user needs 100 kbps but is active only **10%** of the time.

- Circuit switching: 1 Mbps / 100 kbps = **10 users**.
- Packet switching with **35 users**: the chance that more than 10 are active at once is about **0.0004**.

So packet switching supports 3.5× as many users with almost the same experience.

## Interview Questions

> [!question]- Why did the Internet choose packet switching over circuit switching?
> Data traffic is bursty, so sharing links on demand is far more efficient than reserving circuits. Packet switching is also simpler and more robust, since there's no per-connection state in the core and traffic can route around failures.

> [!question]- What is the end-to-end principle?
> Functions like reliability and ordering should be implemented at the end hosts rather than inside the network, keeping the core simple. TCP provides reliability over the best-effort IP datagram service.

> [!question]- When is circuit switching still better?
> For constant-rate, delay-sensitive traffic that needs guaranteed bandwidth and fixed latency, such as traditional telephony or some industrial and real-time links.

---
[[cn-090-message-switching|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-092-comparisons-between-all-3|Next →]]
