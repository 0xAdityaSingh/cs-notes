---
course: Operating Systems
module: 12
module_name: "File System in Operating System"
order: 122
title: "Contiguous, Linked, and Indexed File Allocation"
difficulty: 
tags: [os, os-module-12]
status: todo
---
# Contiguous, Linked, and Indexed File Allocation

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 12: File System in Operating System</span>

> [!abstract] Concept
> **Contiguous allocation** stores a file in a run of consecutive blocks: fastest access, but suffers **external fragmentation** and growth problems. **Linked allocation** chains scattered blocks through next-pointers: no fragmentation, but slow random access and fragile pointers. **Indexed allocation** keeps all block addresses in an **index block**: direct access without external fragmentation, at the cost of index overhead.

## Key Points

- **Contiguous:** directory entry = (start, length). Block i → address `start + i`. Must know the size up front; compaction needed.
- **Linked:** directory entry = (first, last). Each block loses space to the pointer (e.g. 4 of 512 bytes). One bad pointer loses the rest of the file. **Clusters** reduce pointer overhead.
- **FAT:** linked allocation with the chain stored in a table, so it can be cached and scanned quickly.
- **Indexed:** directory entry = index block. Wastes a whole index block for tiny files.
- Large files under indexed allocation: **linked index blocks**, **multilevel index**, or the **combined** scheme (UNIX inode: direct + single/double/triple indirect).

## Example

**Linked allocation** of a file stored in blocks 9 → 16 → 1 → 10 → 25:

```mermaid
flowchart LR
    DIR["Directory: start 9, end 25"] --> B9[block 9] --> B16[block 16] --> B1[block 1] --> B10[block 10] --> B25["block 25 (end)"]
```

**Indexed allocation** of the same file: index block 19 holds `[9, 16, 1, 10, 25]`.

```mermaid
flowchart LR
    DIR2["Directory: index block 19"] --> IX[("Index block 19")]
    IX --> C9[block 9]
    IX --> C16[block 16]
    IX --> C1[block 1]
    IX --> C10[block 10]
    IX --> C25[block 25]
```

To read the 4th block: linked allocation follows 3 pointers (9 → 16 → 1 → 10); indexed allocation reads entry 3 of the index directly.

## Interview Questions

> [!question]- What are the pros and cons of contiguous allocation?
> Pros: simple, very fast sequential and direct access (minimal seeks). Cons: external fragmentation, and files are hard to grow because the following blocks may be taken.

> [!question]- Why is linked allocation unreliable?
> Each block's pointer is the only link to the rest of the file; if one pointer is corrupted, every block after it is lost. Doubly linked lists or storing the file name and block number in each block reduce the risk.

> [!question]- How does the UNIX inode handle both small and large files?
> It combines schemes: 12 direct pointers serve small files with no extra reads, while single, double and triple indirect pointers extend the index for large files.

---
[[os-121-file-allocation-methods|← Prev]] · [[00-os-index|Operating Systems]] · [[os-123-free-space-management|Next →]]
