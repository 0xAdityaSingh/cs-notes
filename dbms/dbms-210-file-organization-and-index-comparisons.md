---
course: DBMS
kind: lesson
module: 18
module_name: "Storage and Query Execution: Missing Foundations"
order: 210
title: "File organization and index comparisons"
difficulty: 
tags: [dbms, dbms-module-18]
status: todo
---
# File organization and index comparisons

<span class="badge topic">DBMS</span> <span class="badge topic">Module 18: Storage and Query Execution: Missing Foundations</span>

> [!abstract] Concept
> **File organization** is how a table's records are arranged on disk: in arrival order (**heap**), sorted by a key (**sequential / clustered**), or placed by a **hash** of a key. **Indexes** are extra structures that speed up access on top of that. Each choice trades off how fast you can insert, look up a single key, and scan a range.

## Key Points

- **Heap file:** append anywhere; fast inserts; any search is a full scan without an index (PostgreSQL tables are heaps).
- **Sorted / clustered file:** records kept in key order; fast range scans; inserts must find their place (InnoDB clustered index).
- **Hash file:** key → bucket; O(1) equality lookups, useless for ranges or ordering.
- **Primary (clustering) index:** on the key the file is sorted by; can be **sparse** (one entry per page). **Secondary index:** on another column; must be **dense** (one entry per record).
- **B+ tree index:** balanced, supports equality, range and ordering; the default almost everywhere.
- **Hash index:** equality only (MySQL MEMORY engine, InnoDB's internal adaptive hash index).
- **Bitmap index:** one bit-vector per value; great for low-cardinality columns in analytics, poor under heavy writes.

## Example

| Organization / index | Insert | Equality lookup | Range scan | Typical use |
|---|---|---|---|---|
| Heap, no index | Very fast (append) | Full scan | Full scan | Logs, staging |
| Sorted (clustered) file | Slower (keep order) | Binary search / tree | Very fast (contiguous) | InnoDB tables |
| Hash file / hash index | Fast | ~1 bucket read | Not supported | Key-value lookups |
| B+ tree index | O(log n) | O(log n), ~3–4 page reads | Fast (linked leaves) | General purpose |
| Bitmap index | Expensive | Fast for low cardinality | Bit operations | Data warehouses |

```mermaid
flowchart TD
    Q{"Main access pattern?"} -->|"Append, rarely read"| H[Heap]
    Q -->|"Exact key only"| HS[Hash]
    Q -->|"Ranges and sorting"| BT["B+ tree / clustered"]
    Q -->|"Analytics on low-cardinality columns"| BM[Bitmap]
```

## Interview Questions

> [!question]- Dense vs sparse index?
> A dense index has an entry for every record. A sparse index has an entry for only some records (e.g. one per page) and only works when the file is sorted on the index key. Secondary indexes must be dense.

> [!question]- Why don't hash indexes support range queries?
> Hashing scatters neighbouring key values into unrelated buckets, so there's no order to scan. Finding all keys between 10 and 20 would mean checking every bucket.

> [!question]- Heap vs clustered organization?
> A heap stores rows in arrival order: inserts are cheap, but every index points to a physical location and ranges on the key aren't contiguous. A clustered organization keeps rows sorted by a key: range scans on that key are sequential, but inserts must go to the correct place and can cause page splits.

---
[[dbms-209-index-strategy-at-scale|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-211-how-joins-and-aggregates-execute|Next →]]
