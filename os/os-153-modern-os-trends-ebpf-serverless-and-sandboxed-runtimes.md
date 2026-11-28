---
course: Operating Systems
module: 14
module_name: "OS Security, Virtualization, Containers, and Interview Revision"
order: 153
title: "Modern OS Trends: eBPF, Serverless, and Sandboxed Runtimes"
difficulty: 
tags: [os, os-module-14]
status: todo
---
# Modern OS Trends: eBPF, Serverless, and Sandboxed Runtimes

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 14: OS Security, Virtualization, Containers, and Interview Revision</span>

> [!abstract] Concept
> Three trends are reshaping how OS features are used. **eBPF** lets you safely run small programs **inside the kernel** without writing kernel modules. **Serverless** platforms run functions on demand, so the OS must start isolated environments in milliseconds. **Sandboxed runtimes** (gVisor, Firecracker, WebAssembly) give container-like speed with stronger, VM-like isolation.

## Key Points

- **eBPF:** programs are checked by an in-kernel **verifier** (no crashes, no infinite loops), then JIT-compiled; they attach to kprobes, tracepoints, network hooks (XDP) and security hooks.
- eBPF uses: observability (bpftrace, Pixie), networking and load balancing (Cilium, Katran), security (Falco, Tetragon).
- **Serverless (FaaS):** AWS Lambda, Cloud Functions; scale to zero, pay per call; the challenge is **cold-start latency**.
- **Firecracker:** a minimal KVM-based micro-VM (boots in about 125 ms) used by AWS Lambda and Fargate.
- **gVisor:** a user-space kernel that intercepts container system calls, shrinking the host kernel attack surface.
- **WebAssembly (WASI):** portable, sandboxed bytecode that starts in microseconds; used for edge functions and plugins.

## Example

```mermaid
flowchart LR
    U["eBPF program (C / bpftrace)"] --> V{In-kernel verifier}
    V -->|safe| J[JIT compile]
    V -->|unsafe| X[Rejected]
    J --> H["Attach: tracepoint, kprobe, XDP, LSM hook"]
    H --> M[("eBPF maps")]
    M --> T["User-space tool reads results"]
```

## Interview Questions

> [!question]- What is eBPF?
> A kernel facility for running sandboxed, verified programs inside the Linux kernel at hook points (tracing, networking, security) without changing kernel source or loading modules.

> [!question]- Why is the eBPF verifier important?
> It proves a program can't crash or hang the kernel: it checks memory accesses are safe, loops are bounded and only allowed helpers are called, before the program is loaded.

> [!question]- How do Firecracker micro-VMs help serverless platforms?
> They provide hardware-level (KVM) isolation between tenants while booting in around a hundred milliseconds with a tiny memory footprint, combining VM security with near-container speed.

---
[[os-152-os-observability-and-performance-debugging|← Prev]] · [[00-os-index|Operating Systems]] · [[os-154-os-concepts-in-backend-systems-and-databases|Next →]]
