---
course: Operating Systems
module: 9
module_name: "Memory Management in Operating System"
order: 83
title: "Stack, Heap, Code, and Data Segments"
difficulty: Core
tags: [os, os-module-9]
status: todo
---
# Stack, Heap, Code, and Data Segments

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 9: Memory Management in Operating System</span>

> [!abstract] Concept
> A process's memory is divided into **segments**: **text (code)** holds instructions, **data** holds initialised globals, **BSS** holds zero-initialised globals, the **heap** holds dynamically allocated memory, and the **stack** holds function call frames and local variables.

## Key Points

- **Text:** read-only + executable; can be shared between processes running the same program.
- **Data:** initialised global/static variables (`int x = 5;`).
- **BSS:** uninitialised or zero globals (`int y;`); takes no space in the executable file.
- **Heap:** `malloc` / `new`; grows **up**; managed by the program (leaks, fragmentation).
- **Stack:** local variables, return addresses, saved registers; grows **down**; automatic; limited size (often 8 MB) → **stack overflow** on deep recursion.
- Each thread has its own stack; all threads share the heap.

## Example

```c
int g = 10;            // data
int h;                 // BSS
const char* s = "hi";  // pointer in data, string literal in read-only data

int main() {           // code in text
    int local = 5;     // stack
    int* p = malloc(4);// p on stack, *p on heap
}
```
![[layers-855dad8b.svg]]

## Interview Questions

> [!question]- What is the difference between the data and BSS segments?
> Data holds explicitly initialised globals and statics; BSS holds uninitialised (zero) ones. BSS doesn't take space in the executable file; it's zero-filled at load time.

> [!question]- Stack vs heap?
> The stack stores function frames and locals, is managed automatically (LIFO), is fast and limited in size. The heap stores dynamically allocated memory, is managed manually or by GC, is larger and slower, and can fragment.

> [!question]- What causes a stack overflow?
> Using more stack than its limit, usually from very deep or infinite recursion or huge local arrays.

---
[[os-082-address-space-in-operating-system|← Prev]] · [[00-os-index|Operating Systems]] · [[os-084-memory-allocation-apis-malloc-free-brk-and-mmap|Next →]]
