---
course: Operating Systems
module: 12
module_name: "File System in Operating System"
order: 119
title: "File Permissions and ACLs"
difficulty: 
tags: [os, os-module-12]
status: todo
---
# File Permissions and ACLs

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 12: File System in Operating System</span>

> [!abstract] Concept
> UNIX protects files with **permission bits**: **read (r)**, **write (w)** and **execute (x)** for three classes: the **owner (user)**, the file's **group**, and **others**. **Access Control Lists (ACLs)** extend this by granting specific permissions to any number of named users and groups, for finer control.

## Key Points

- Shown as `-rwxr-xr--`: type, then owner, group and others triplets.
- Octal: r = 4, w = 2, x = 1. `chmod 754` = `rwxr-xr--`.
- On directories: r = list names, w = create/delete entries, x = enter / traverse (`cd`).
- Special bits: **setuid** (run as the file's owner, e.g. `passwd`), **setgid**, **sticky bit** (on `/tmp`, only owners can delete their files).
- `umask` sets which bits are removed by default for new files (e.g. umask 022 → new files 644, directories 755).
- ACLs: `setfacl -m u:bob:rw file`, `getfacl file`. Windows NTFS uses ACLs natively.

## Example

```bash
$ ls -l report.sh
-rwxr-xr-- 1 alice dev 1200 Nov 28 report.sh
#  owner alice: rwx (7)   group dev: r-x (5)   others: r-- (4)

$ chmod 640 report.sh          # rw- r-- ---
$ setfacl -m u:bob:rw report.sh  # bob gets rw even though he's in "others"
```

## Interview Questions

> [!question]- What does chmod 754 mean?
> Owner gets rwx (7), group gets r-x (5), others get r-- (4).

> [!question]- What does the execute bit mean on a directory?
> Permission to traverse it: access files inside by name or cd into it. Read permission alone only lets you list the names.

> [!question]- What is the setuid bit?
> When set on an executable, the program runs with the file owner's privileges instead of the caller's. passwd uses it so ordinary users can update the root-owned password file.

---
[[os-118-hard-link-vs-soft-link|← Prev]] · [[00-os-index|Operating Systems]] · [[os-120-directory-structure-in-operating-system|Next →]]
