---
course: Operating Systems
module: 12
module_name: "File System in Operating System"
order: 120
title: "Directory Structure in Operating System"
difficulty: 
tags: [os, os-module-12]
status: todo
---
# Directory Structure in Operating System

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 12: File System in Operating System</span>

> [!abstract] Concept
> The **directory structure** decides how files are organised and named. The options grow from a **single-level** directory (everyone shares one namespace) to **two-level** (one directory per user), **tree-structured** (nested subdirectories, the common case), and **acyclic-graph** or **general graph** structures that allow sharing through links.

## Key Points

- **Single-level:** simple; every name must be unique across all users. Impractical beyond tiny systems.
- **Two-level:** a master directory with one user directory each; isolates users, but makes sharing awkward.
- **Tree:** arbitrary depth, absolute and relative paths, current working directory. Used by all modern OSes.
- **Acyclic graph:** files or directories shared through links; deletion needs reference counts.
- **General graph:** allows cycles; traversal needs cycle detection, and deletion needs garbage collection.
- Directory implementation: a **linear list** (simple, O(n) lookup) or a **hash table / B-tree** (fast lookup; ext4 uses an htree, NTFS a B+ tree).

## Example

```mermaid
flowchart TD
    R["/ (root)"] --> U[users]
    R --> B[bin]
    U --> A[alice]
    U --> C[carol]
    A --> P[projects]
    P --> F1[os-notes.md]
    C --> F2[shared.md]
    P -. "link (acyclic graph)" .-> F2
```

## Interview Questions

> [!question]- Compare single-level, two-level and tree-structured directories.
> Single-level puts all files in one directory, so names collide. Two-level gives each user a directory but makes grouping and sharing hard. A tree allows nested subdirectories, paths and grouping, and is what modern systems use.

> [!question]- What problem does an acyclic-graph directory structure solve, and what does it add?
> It allows sharing a file or directory under multiple paths via links. It adds complexity: deletion needs reference counting, and traversals must avoid visiting shared items twice.

> [!question]- How are directories typically implemented for fast lookup?
> With hash tables or balanced trees (B-trees / htree) instead of linear lists, so finding a name in a large directory is fast.

---
[[os-119-file-permissions-and-acls|← Prev]] · [[00-os-index|Operating Systems]] · [[os-121-file-allocation-methods|Next →]]
