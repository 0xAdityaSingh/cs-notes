---
course: DBMS
kind: lesson
module: 17
module_name: "Data Storage, Keys, and Query Optimization"
order: 207
title: "How a B+ Tree Is Built with Data"
difficulty: Pro
tags: [dbms, dbms-module-17]
status: todo
---
# How a B+ Tree Is Built with Data

<span class="badge pro">Pro</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 17: Data Storage, Keys, and Query Optimization</span>

> [!abstract] Concept
> A **B+ tree** keeps keys sorted in **leaf** nodes that are linked left to right, with **internal** nodes holding only separator keys that guide the search. When a node overflows it **splits** and pushes a separator up; when the root splits, the tree grows **one level taller**. That's why every leaf is always at the same depth and every lookup costs the same number of page reads.

## Key Points

- Leaves hold all keys (and, in InnoDB's clustered index, the rows); internal nodes hold copies of separator keys.
- **Leaf split:** half the keys move to a new leaf; the new leaf's first key is **copied** up.
- **Internal split:** the middle key is **moved** up (not copied).
- The tree grows at the **root**, so it stays perfectly balanced.
- **Fanout** is huge in practice (16 KB page, ~14-byte entries → ~1,170 children), so trees are shallow.
- Leaves are linked, so range scans walk sideways without going back up.
- InnoDB detects **sequential inserts** and splits at the insertion point instead of 50/50, leaving pages nearly full.

## Example

Toy tree with **at most 3 keys per node**, inserting `10, 20, 30, ..., 100` in order (built with a small script that follows the split rules above).

- Inserting 40 overflows the leaf `[10 20 30 40]` → split into `[10 20]` and `[30 40]`, copy **30** up to a new root.
- Further splits copy 50, 70 and 90 up; the root `[30 50 70 90]` then overflows → **70** moves up into a new root, and the tree is now 3 levels deep.

```mermaid
flowchart TD
    R["70"] --> I1["30 | 50"]
    R --> I2["90"]
    I1 --> L1["10 | 20"]
    I1 --> L2["30 | 40"]
    I1 --> L3["50 | 60"]
    I2 --> L4["70 | 80"]
    I2 --> L5["90 | 100"]
    L1 -.-> L2
    L2 -.-> L3
    L3 -.-> L4
    L4 -.-> L5
```
Dashed arrows are the leaf links used by range scans. With textbook 50/50 splits, sequential keys leave every leaf **half full**; this is exactly why InnoDB special-cases sequential inserts.

The same keys inserted in a shuffled order (`40, 10, 90, 30, 70, 20, 100, 60, 50, 80`) give a 2-level tree with root `[40 | 60 | 90]` and leaves `[10 20 30]`, `[40 50]`, `[60 70 80]`, `[90 100]`: same keys, different shape.

**How tall does a real tree get?** 100 million rows, 16 KB pages, ~16 rows per leaf page, fanout ~1,170 → 6,250,000 leaves → **height 4** (root + 2 internal levels + leaves). Any row is at most 4 page reads away, and the top levels are almost always cached.

## Interview Questions

> [!question]- What's the difference between a leaf split and an internal-node split in a B+ tree?
> A leaf split copies the first key of the new right leaf up into the parent, so it still appears in a leaf. An internal split moves the middle key up, removing it from both halves.

> [!question]- Why are B+ trees always balanced?
> They only grow at the root: when the root splits, a new root is created above it, so all leaves move one level down together and stay at the same depth.

> [!question]- Why is a B+ tree with 100 million rows only about 4 levels deep?
> Each internal page holds about a thousand child pointers, so each level multiplies capacity by ~1,000: 1,170² × 16 rows per leaf already exceeds 20 million, and one more level covers billions.

---
[[dbms-206-where-rows-actually-live|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-208-why-the-wrong-primary-key-can-quietly-destroy-you|Next →]]
