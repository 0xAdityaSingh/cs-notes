---
course: Operating Systems
module: 14
module_name: "OS Security, Virtualization, Containers, and Interview Revision"
order: 144
title: "Users, Groups, Authentication, and Authorization"
difficulty: 
tags: [os, os-module-14]
status: todo
---
# Users, Groups, Authentication, and Authorization

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 14: OS Security, Virtualization, Containers, and Interview Revision</span>

> [!abstract] Concept
> **Authentication** answers "**who are you?**" (proving identity, e.g. with a password or key). **Authorization** answers "**what are you allowed to do?**" (checking permissions). On UNIX-like systems every process runs as a **user (UID)** with a primary **group (GID)** and supplementary groups, and the kernel checks those IDs against each resource's permissions.

## Key Points

- Users are identified by a numeric **UID**; `root` is UID 0 and bypasses most permission checks.
- Groups (**GID**) let you grant the same access to many users at once.
- Accounts live in `/etc/passwd`; password hashes (salted, e.g. SHA-512 or yescrypt) live in `/etc/shadow`, readable only by root.
- Authentication methods: passwords, SSH keys, tokens/OTP, biometrics; **PAM** plugs them into Linux login.
- A process has a **real UID** (who started it) and an **effective UID** (whose permissions it uses); **setuid** programs like `passwd` run with the owner's effective UID.
- Principle of **least privilege:** run services as dedicated unprivileged users, use `sudo` for occasional admin tasks.

## Example

```mermaid
sequenceDiagram
    participant U as User
    participant L as login / sshd
    participant K as Kernel
    U->>L: username + password / key
    L->>L: authenticate (PAM checks /etc/shadow)
    L->>K: start shell with UID 1000, GIDs
    U->>K: open("/etc/shadow")
    K-->>U: EACCES: authorization check failed
```

## Interview Questions

> [!question]- Difference between authentication and authorization?
> Authentication verifies identity (who you are), e.g. by password or key. Authorization decides what an authenticated identity may access, e.g. via file permissions or ACLs.

> [!question]- What is a setuid program?
> An executable with the setuid bit set: it runs with the effective UID of the file's owner instead of the caller. `passwd` uses it to update /etc/shadow as root on behalf of ordinary users.

> [!question]- Why are password hashes stored in /etc/shadow instead of /etc/passwd?
> /etc/passwd must be world-readable for things like username lookups. Moving the hashes to root-only /etc/shadow stops ordinary users from copying them for offline cracking.

---
[[os-143-booting-bios-vs-uefi-and-bootloader|← Prev]] · [[00-os-index|Operating Systems]] · [[os-145-access-control-models-acls-access-matrix-and-capabilities|Next →]]
