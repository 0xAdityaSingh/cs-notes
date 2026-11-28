---
course: Operating Systems
module: 12
module_name: "File System in Operating System"
order: 118
title: "Hard Link vs Soft Link"
difficulty: 
tags: [os, os-module-12]
status: todo
---
# Hard Link vs Soft Link

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 12: File System in Operating System</span>

> [!abstract] Concept
> A **hard link** is an additional **directory entry pointing to the same inode**: two names for the same file, and the data survives until every name is deleted. A **soft (symbolic) link** is a separate small file that contains the **path** of another file, like a shortcut; if the target is deleted, the symlink **dangles**.

## Key Points

- Hard link: same inode number; increments the inode's **link count**; data freed only when the count hits 0 and no process has it open.
- Hard links can't cross file systems and (normally) can't point to directories (to avoid cycles).
- Soft link: its own inode; stores a path; can point to directories and across file systems.
- Soft links break if the target is moved or deleted; hard links don't.
- Commands: `ln target name` (hard), `ln -s target name` (soft).
- Deleting a file (`rm`) actually just **unlinks** a name; that's why the system call is `unlink()`.

## Example

```mermaid
flowchart LR
    A["a.txt"] --> I[(inode 501: data)]
    B["b.txt (hard link)"] --> I
    S["s.txt (symlink)"] -->|"stores the path a.txt"| A
```

| | Hard link | Soft link |
|---|---|---|
| Points to | Inode | Path name |
| Own inode | No (shares one) | Yes |
| Cross file systems | No | Yes |
| Link to directories | No | Yes |
| Target deleted | Data still accessible | Link dangles |

## Interview Questions

> [!question]- What is the difference between a hard link and a soft link?
> A hard link is another directory entry for the same inode, so it's indistinguishable from the original name. A soft link is a separate file containing a path to the target, so it breaks if the target is removed.

> [!question]- What happens to the data when you delete the original file but a hard link exists?
> Nothing: deleting removes one name and decrements the link count. The data stays until the link count reaches zero and no process holds the file open.

> [!question]- Why can't hard links point to directories?
> It could create cycles in the directory tree, breaking tools that traverse it and making the reference counting for directory deletion ambiguous.

---
[[os-117-inode-fcb-and-file-metadata|← Prev]] · [[00-os-index|Operating Systems]] · [[os-119-file-permissions-and-acls|Next →]]
