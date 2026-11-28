---
course: Operating Systems
module: 14
module_name: "OS Security, Virtualization, Containers, and Interview Revision"
order: 146
title: "Privilege Separation, Sandboxing, and File System Encryption"
difficulty: 
tags: [os, os-module-14]
status: todo
---
# Privilege Separation, Sandboxing, and File System Encryption

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 14: OS Security, Virtualization, Containers, and Interview Revision</span>

> [!abstract] Concept
> Three defences limit the damage when something goes wrong. **Privilege separation** splits a program so only a tiny part runs with high privileges. **Sandboxing** confines a process so it can touch only what it needs. **File system encryption** protects data at rest, so a stolen disk is useless without the key.

## Key Points

- **Privilege separation:** e.g. OpenSSH runs a small privileged monitor plus an unprivileged child that parses network input.
- **Dropping privileges:** start as root to bind port 80, then switch to an unprivileged user (`setuid`).
- **Linux capabilities** split root's power into pieces (`CAP_NET_BIND_SERVICE`, `CAP_SYS_ADMIN`…), so a process gets only what it needs.
- **Sandboxing tools:** `seccomp` (filter system calls), namespaces, `chroot`, AppArmor / SELinux profiles, browser renderer sandboxes.
- **Full-disk encryption:** LUKS / dm-crypt (Linux), BitLocker (Windows), FileVault (macOS).
- **File-level encryption:** fscrypt, eCryptfs; keys can differ per user or directory.
- Encryption protects data at rest only; once the OS has unlocked the disk, running processes see plaintext.

## Example

```mermaid
flowchart LR
    N[Network input] --> W["Worker process (unprivileged, seccomp sandbox)"]
    W -->|"narrow IPC requests"| M["Monitor process (privileged, small)"]
    M --> R[(Keys, PTY, auth database)]
```
A bug in the worker that parses untrusted input can't directly reach root-only resources.

## Interview Questions

> [!question]- What is privilege separation?
> Designing a program so that its privileged operations live in a small, carefully audited component, while the bulk of the code, especially code handling untrusted input, runs with minimal privileges.

> [!question]- What does seccomp do?
> It lets a process restrict which system calls it (and its children) may make. A disallowed call is blocked or kills the process, which shrinks the kernel attack surface for sandboxed code.

> [!question]- Does full-disk encryption protect against malware on a running machine?
> No. It protects data at rest, e.g. a stolen laptop or disk. Once the system is booted and the volume unlocked, processes, including malware running as the user, see decrypted data.

---
[[os-145-access-control-models-acls-access-matrix-and-capabilities|← Prev]] · [[00-os-index|Operating Systems]] · [[os-147-common-os-security-risks|Next →]]
