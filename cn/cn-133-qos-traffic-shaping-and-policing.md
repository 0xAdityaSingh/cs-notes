---
course: Computer Networks
module: 14
module_name: "Network Performance"
order: 133
title: "QoS, Traffic Shaping, and Policing"
difficulty: Pro
tags: [cn, cn-module-14]
status: todo
---
# QoS, Traffic Shaping, and Policing

<span class="badge pro">Pro</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 14: Network Performance</span>

> [!abstract] Concept
> **Quality of Service (QoS)** gives some traffic **better treatment** than other traffic, for example prioritising voice over backups. Traffic is **classified** and **marked** (e.g. DSCP values in the IP header), then devices queue and schedule it differently. **Shaping** smooths excess traffic by **delaying** it in a buffer; **policing** enforces a limit by **dropping or re-marking** excess packets immediately.

## Key Points

- Steps: **classify → mark → queue / schedule → shape or police**.
- **DSCP** (6 bits in the IP header) carries the class, e.g. EF (Expedited Forwarding) for voice.
- Scheduling: priority queueing, weighted fair queueing (WFQ), class-based queueing.
- **Shaping:** buffers excess, output is smooth, adds delay; typically on egress (e.g. to match an ISP rate).
- **Policing:** drops or re-marks excess, no added delay, bursty for TCP; typically on ingress at the provider edge.
- Both are built on **token bucket** logic.
- QoS only matters when links are congested; it can't create bandwidth.

## Example

| | Traffic shaping | Traffic policing |
|---|---|---|
| Excess traffic | Queued (delayed) | Dropped or re-marked |
| Output | Smooth | Bursty, saw-tooth for TCP |
| Added latency | Yes | No |
| Needs buffer | Yes | No |
| Typical place | Customer egress | Provider ingress |

## Interview Questions

> [!question]- What is QoS?
> A set of techniques that classify traffic and give different classes different treatment (priority, bandwidth share, drop preference) so important or latency-sensitive traffic performs well during congestion.

> [!question]- Difference between traffic shaping and policing?
> Shaping delays excess packets in a buffer to smooth the output rate; policing drops or re-marks packets that exceed the rate immediately, without buffering.

> [!question]- What is DSCP?
> The Differentiated Services Code Point: 6 bits in the IP header that mark a packet's traffic class, so routers along the path can apply the matching QoS treatment.

---
[[cn-132-congestion-bufferbloat-and-congestion-collapse-loop|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-134-rate-limiting|Next →]]
