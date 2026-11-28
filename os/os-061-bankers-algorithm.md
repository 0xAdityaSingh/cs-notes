---
course: Operating Systems
module: 7
module_name: "Deadlock, Starvation, and Concurrency Bugs"
order: 61
title: "Banker's Algorithm"
difficulty: Core
tags: [os, os-module-7]
status: todo
---
# Banker's Algorithm

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 7: Deadlock, Starvation, and Concurrency Bugs</span>

> [!abstract] Concept
> The **Banker's algorithm** (Dijkstra) is the classic deadlock-avoidance algorithm for resources with **multiple instances**. Like a banker who never lends money in a way that might leave it unable to satisfy all customers, the OS grants a request only if the resulting state is **safe**.

## Key Points

- Data: `Available[m]`, `Max[n][m]`, `Allocation[n][m]`, `Need = Max − Allocation`.
- **Safety algorithm:** `Work = Available`; repeatedly find an unfinished process with `Need ≤ Work`, let it finish: `Work += Allocation`. If all finish → safe.
- **Resource-request algorithm:** if `Request ≤ Need` and `Request ≤ Available`, pretend to allocate and run the safety algorithm; roll back if unsafe.
- Complexity: O(m · n²) per safety check.
- Impractical for most OSes (needs max claims, a fixed number of processes) but a favourite exam numerical.

## Example

Resources A = 10, B = 5, C = 7. **Available = (3, 3, 2)**.

| Process | Allocation (A B C) | Max (A B C) | Need (A B C) |
|---|---|---|---|
| P0 | 0 1 0 | 7 5 3 | 7 4 3 |
| P1 | 2 0 0 | 3 2 2 | 1 2 2 |
| P2 | 3 0 2 | 9 0 2 | 6 0 0 |
| P3 | 2 1 1 | 2 2 2 | 0 1 1 |
| P4 | 0 0 2 | 4 3 3 | 4 3 1 |

Safety check:
1. Work (3,3,2): P1 needs (1,2,2) ✓ → Work = (5,3,2)
2. P3 needs (0,1,1) ✓ → Work = (7,4,3)
3. P4 needs (4,3,1) ✓ → Work = (7,4,5)
4. P0 needs (7,4,3) ✓ → Work = (7,5,5)
5. P2 needs (6,0,0) ✓ → Work = (10,5,7)

**Safe sequence: P1 → P3 → P4 → P0 → P2.**

## Interview Questions

> [!question]- How is the Need matrix computed?
> Need[i][j] = Max[i][j] − Allocation[i][j]: the remaining resources each process may still request.

> [!question]- Describe the safety algorithm.
> Set Work = Available and Finish[i] = false. Repeatedly find a process with Finish false and Need ≤ Work; set Work += its Allocation and Finish true. If all processes finish, the state is safe.

> [!question]- Why isn't the Banker's algorithm used in general-purpose OSes?
> Processes rarely know their maximum needs, the number of processes changes constantly, and running the O(m·n²) check on every request is costly.

---
[[os-060-deadlock-avoidance|← Prev]] · [[00-os-index|Operating Systems]] · [[os-062-deadlock-detection|Next →]]
