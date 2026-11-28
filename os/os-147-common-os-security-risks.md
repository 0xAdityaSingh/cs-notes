---
course: Operating Systems
module: 14
module_name: "OS Security, Virtualization, Containers, and Interview Revision"
order: 147
title: "Common OS Security Risks"
difficulty: 
tags: [os, os-module-14]
status: todo
---
# Common OS Security Risks

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 14: OS Security, Virtualization, Containers, and Interview Revision</span>

> [!abstract] Concept
> Most OS-level attacks fall into a few families: **memory-safety bugs** that let attackers run code, **privilege escalation** from a normal user to root, **malware** that persists on the system, and **side channels** that leak data across isolation boundaries. Modern OSes stack several mitigations so a single bug isn't enough.

## Key Points

- **Buffer overflow:** writing past a buffer overwrites return addresses or function pointers → code execution.
- **Privilege escalation:** abusing a buggy setuid program, kernel bug or misconfiguration to gain root.
- **Malware:** viruses, worms, trojans, rootkits (hide inside the kernel), ransomware.
- **Side channels:** Spectre / Meltdown leak memory through CPU caches and speculative execution.
- **TOCTOU race:** a file is checked, then swapped (e.g. via a symlink) before it's used.
- Mitigations: **ASLR**, **DEP / NX** (no-execute pages), **stack canaries**, **KASLR**, **KPTI**, prompt patching, least privilege.

## Example

| Risk | Example | Main mitigations |
|---|---|---|
| Stack buffer overflow | `strcpy` into a fixed buffer | Stack canaries, NX, ASLR, bounds-checked APIs |
| Privilege escalation | Exploit a setuid binary | Least privilege, capabilities, patching |
| Rootkit | Malicious kernel module | Secure boot, module signing |
| Speculative side channel | Meltdown reads kernel memory | KPTI, microcode updates |
| TOCTOU | `access()` then `open()` on a swapped symlink | Open first, then check the descriptor (`fstat`) |

## Interview Questions

> [!question]- How does a stack buffer overflow lead to code execution?
> Writing past a local buffer overwrites the saved return address on the stack. When the function returns, execution jumps to an address the attacker chose, such as injected shellcode or existing code (return-oriented programming).

> [!question]- What is ASLR?
> Address Space Layout Randomization: the stack, heap, libraries and executable are placed at random addresses on each run, so attackers can't hard-code the addresses their exploit needs.

> [!question]- What is a TOCTOU vulnerability?
> Time-of-check to time-of-use: a program checks a resource (e.g. file permissions) and later uses it, and an attacker changes the resource in between, for example by replacing the file with a symlink.

---
[[os-146-privilege-separation-sandboxing-and-file-system-encryption|← Prev]] · [[00-os-index|Operating Systems]] · [[os-148-virtual-machines-and-hypervisors|Next →]]
