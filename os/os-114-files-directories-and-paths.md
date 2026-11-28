---
course: Operating Systems
module: 12
module_name: "File System in Operating System"
order: 114
title: "Files, Directories, and Paths"
difficulty: 
tags: [os, os-module-12]
status: todo
---
# Files, Directories, and Paths

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 12: File System in Operating System</span>

> [!abstract] Concept
> A **file** is a named collection of related data stored on secondary storage, the OS's basic unit of persistent storage. A **directory** is a special file that maps **names to files** (or to inodes). A **path** is the sequence of directory names that locates a file: **absolute** paths start from the root (`/`), **relative** paths start from the current working directory.

## Key Points

- File attributes: name, type, size, location, owner, permissions, timestamps (created, modified, accessed).
- File operations: create, open, read, write, seek (reposition), truncate, close, delete.
- File types: regular, directory, symbolic link, device (character / block), pipe (FIFO), socket.
- Absolute path: `/home/alice/notes.txt`. Relative path: `../bob/todo.txt`.
- `.` = current directory, `..` = parent directory.
- Path resolution walks one component at a time, checking permissions on each directory.

## Example

```mermaid
flowchart TD
    R["/"] --> H[home]
    R --> E[etc]
    H --> A[alice]
    H --> B[bob]
    A --> N[notes.txt]
    B --> T[todo.txt]
```
From `/home/alice`, the absolute path `/home/bob/todo.txt` and the relative path `../bob/todo.txt` name the same file.

## Interview Questions

> [!question]- What is the difference between an absolute and a relative path?
> An absolute path starts at the root directory and is valid from anywhere; a relative path is interpreted from the process's current working directory.

> [!question]- What attributes does the OS keep for a file?
> Name, identifier (inode number), type, location of its data blocks, size, protection information, owner, and timestamps for creation, last modification and last access.

> [!question]- Is a directory a file?
> Yes, in UNIX a directory is a special file whose contents are entries mapping names to inode numbers. Only the kernel can write it directly.

---
[[os-113-file-system-in-operating-system|← Prev]] · [[00-os-index|Operating Systems]] · [[os-115-file-descriptor-in-operating-system|Next →]]
