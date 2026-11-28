---
course: Operating Systems
module: 14
module_name: "OS Security, Virtualization, Containers, and Interview Revision"
order: 145
title: "Access Control Models: ACLs, Access Matrix, and Capabilities"
difficulty: 
tags: [os, os-module-14]
status: todo
---
# Access Control Models: ACLs, Access Matrix, and Capabilities

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 14: OS Security, Virtualization, Containers, and Interview Revision</span>

> [!abstract] Concept
> An **access control model** decides which **subjects** (users, processes) can perform which **operations** on which **objects** (files, devices). The abstract form is the **access matrix**. Real systems store it either **by column** as **Access Control Lists (ACLs)**, attached to each object, or **by row** as **capabilities**, held by each subject.

## Key Points

- **Access matrix:** rows = subjects (domains), columns = objects, cells = allowed rights (read, write, execute, own).
- **ACL:** each object lists who may do what. Easy to answer "who can access this file?" and to revoke access.
- **Capability list:** each subject holds unforgeable tokens for what it may access. Easy to delegate; hard to revoke.
- UNIX permission bits (`rwx` for owner / group / others) are a compressed ACL; POSIX ACLs (`setfacl`) add per-user entries.
- File descriptors behave like capabilities: once opened, access is checked against the descriptor, not the path.
- Other models: **DAC** (owner decides), **MAC** (system policy decides, e.g. SELinux), **RBAC** (permissions attached to roles).

## Example

| Subject \ Object | file1 | file2 | printer |
|---|---|---|---|
| Alice | read, write | read | print |
| Bob | read | none | none |
| Backup daemon | read | read | none |

Read down a **column** to get the ACL for `file1`: Alice (rw), Bob (r), Backup (r).
Read across a **row** to get Alice's capability list: file1 (rw), file2 (r), printer (print).

## Interview Questions

> [!question]- What is an access matrix?
> A conceptual table with subjects as rows and objects as columns, where each cell lists the operations that subject may perform on that object.

> [!question]- ACL vs capability list?
> An ACL is stored with the object and lists which subjects have which rights (a matrix column). A capability list is stored with the subject and lists the objects it may access (a matrix row). ACLs make revocation easy; capabilities make delegation easy.

> [!question]- DAC vs MAC?
> Under discretionary access control, the resource owner sets permissions (UNIX rwx). Under mandatory access control, a system-wide policy set by administrators decides, and users can't override it (SELinux, AppArmor).

---
[[os-144-users-groups-authentication-and-authorization|← Prev]] · [[00-os-index|Operating Systems]] · [[os-146-privilege-separation-sandboxing-and-file-system-encryption|Next →]]
