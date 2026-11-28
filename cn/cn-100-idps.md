---
course: Computer Networks
module: 11
module_name: "Network Security"
order: 100
title: "IDPS"
difficulty: Core
tags: [cn, cn-module-11]
status: todo
---
# IDPS

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 11: Network Security</span>

> [!abstract] Concept
> An **IDPS (Intrusion Detection and Prevention System)** monitors network or host activity for signs of attacks. An **IDS** only **detects and alerts**; an **IPS** sits **inline** and can **block** malicious traffic in real time. Detection is based on **signatures** of known attacks, **anomalies** from normal behaviour, or protocol **policy violations**.

## Key Points

- **NIDS/NIPS:** watch network traffic (e.g. Snort, Suricata, Zeek). **HIDS/HIPS:** run on hosts, watching logs, files and system calls (e.g. OSSEC, Wazuh).
- **Signature-based:** matches known patterns; accurate for known attacks, blind to new (zero-day) ones.
- **Anomaly-based:** learns a baseline and flags deviations; can catch new attacks, but more **false positives**.
- **IDS** is passive (receives a copy via a SPAN port or tap); **IPS** is inline, so a failure or false positive can block legitimate traffic.
- Key metrics: false positives (benign flagged) vs false negatives (attacks missed).
- Alerts usually feed a **SIEM** for correlation and response.

## Example

```mermaid
flowchart LR
    subgraph IDS[IDS: passive]
        I1[Internet] --> R1[Router] --> S1[Switch] --> H1[Servers]
        S1 -.->|copy via SPAN port| D1[IDS: alert only]
    end
    subgraph IPS[IPS: inline]
        I2[Internet] --> R2[Router] --> P2[IPS: can drop packets] --> H2[Servers]
    end
```

## Interview Questions

> [!question]- Difference between IDS and IPS?
> An IDS monitors traffic passively and raises alerts; an IPS sits inline in the traffic path and can actively block or drop malicious traffic.

> [!question]- Signature-based vs anomaly-based detection?
> Signature-based matches known attack patterns (few false positives, misses new attacks). Anomaly-based compares behaviour against a learned baseline (can detect novel attacks, more false positives).

> [!question]- What is the risk of an IPS?
> Because it's inline, false positives block legitimate traffic and a failure can cut connectivity unless it's configured to fail open, and it adds latency.

---
[[cn-099-firewall-type-comparison-l3-l4-and-l7|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-101-vpns|Next →]]
