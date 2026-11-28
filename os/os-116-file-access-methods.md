---
course: Operating Systems
module: 12
module_name: "File System in Operating System"
order: 116
title: "File Access Methods"
difficulty: 
tags: [os, os-module-12]
status: todo
---
# File Access Methods

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 12: File System in Operating System</span>

> [!abstract] Concept
> **File access methods** define how a program reads and writes data in a file. **Sequential access** processes records in order, one after another. **Direct (random) access** jumps straight to any block by its number. **Indexed access** uses a separate index to find the position of a record by key, then accesses it directly.

## Key Points

- **Sequential:** read next / write next with an implicit pointer. Simple; ideal for logs, media streams, compilers reading source.
- **Direct / relative:** `read(n)` / `seek(n)`, where n is a block number relative to the file start. Needed for databases.
- **Indexed:** an index file maps keys to block numbers; large files may use multi-level indexes (like ISAM).
- Sequential access is easy to simulate on direct access, but not the reverse efficiently (except on tape).
- Access method affects allocation choice: contiguous and indexed allocation support direct access well; linked allocation does not.

## Example

| Method | Operation | Typical use |
|---|---|---|
| Sequential | read next, write next, rewind | Log files, video playback |
| Direct | read block n, write block n, seek | Databases, disk images |
| Indexed | look up key in index, then read block | Large keyed record files (ISAM) |

## Interview Questions

> [!question]- What are the main file access methods?
> Sequential access (records in order), direct or random access (any block by number), and indexed access (look up a key in an index, then jump to the record).

> [!question]- Which access method does a database need?
> Direct access, so it can jump to any record without reading everything before it, often combined with an index.

> [!question]- Why is linked allocation bad for direct access?
> To reach block n you have to follow n pointers from the start of the file, so random access costs O(n) disk reads.

---
[[os-115-file-descriptor-in-operating-system|← Prev]] · [[00-os-index|Operating Systems]] · [[os-117-inode-fcb-and-file-metadata|Next →]]
