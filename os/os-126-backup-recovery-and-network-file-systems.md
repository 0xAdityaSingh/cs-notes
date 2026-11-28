---
course: Operating Systems
module: 12
module_name: "File System in Operating System"
order: 126
title: "Backup, Recovery, and Network File Systems"
difficulty: 
tags: [os, os-module-12]
status: todo
---
# Backup, Recovery, and Network File Systems

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 12: File System in Operating System</span>

> [!abstract] Concept
> Disks fail, files get deleted and ransomware happens, so systems need **backups** to restore data. Backup strategies trade storage and time against how fast and how fully you can recover. **Network file systems** (NFS, SMB) let machines access files stored on another machine as if they were local.

## Key Points

- **Full backup:** copy everything; slow and large, simple restore.
- **Incremental:** copy changes since the **last backup of any kind**; fast and small, restore needs the full + every incremental.
- **Differential:** copy changes since the **last full backup**; grows over time, restore needs the full + the latest differential.
- **3-2-1 rule:** 3 copies, on 2 different media, 1 off-site. **Snapshots** (ZFS, LVM) give instant point-in-time copies.
- Recovery metrics: **RPO** (how much data you can lose) and **RTO** (how long restoring may take).
- **NFS:** client mounts a remote export; operations become RPCs. NFSv3 is stateless; NFSv4 is stateful with locking and better security.
- Network file systems face caching consistency issues: clients cache data, so changes by other clients may appear with a delay (close-to-open consistency in NFS).

## Example

Full backup on Sunday, then daily backups. Restoring on Thursday:

| Strategy | What to restore |
|---|---|
| Incremental | Sunday full + Mon + Tue + Wed + Thu incrementals |
| Differential | Sunday full + Thursday differential |

```mermaid
flowchart LR
    C1[Client A] -->|NFS RPC| S[(NFS server: /export/home)]
    C2[Client B] -->|NFS RPC| S
    S --> D[(Local disk)]
```

## Interview Questions

> [!question]- Incremental vs differential backup?
> Incremental backs up changes since the last backup of any type (small, but restore needs the whole chain). Differential backs up changes since the last full backup (grows daily, but restore needs only the full plus the latest differential).

> [!question]- What is NFS?
> Network File System: a protocol that lets a client mount a directory exported by a remote server and access it through normal file operations, which are translated into RPCs.

> [!question]- What does it mean that NFSv3 is stateless?
> The server keeps no per-client session state; every request carries all the information needed (file handle, offset). A server crash and reboot is transparent to clients, which simply retry, but features like locking need a separate protocol.

---
[[os-125-journaling-and-crash-consistency|← Prev]] · [[00-os-index|Operating Systems]] · [[os-127-hdd-vs-ssd|Next →]]
