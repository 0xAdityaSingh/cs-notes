---
number: 201
title: "Topological Sort (Kahn's Algorithm)"
difficulty: Core
topics: [Graphs, Topological Sort]
tags: [dsa, graphs, topological-sort]
status: todo
---
# Topological Sort (Kahn's Algorithm)

<span class="badge core">Core</span> <span class="badge topic">Graphs</span> <span class="badge topic">Topological Sort</span>

> [!abstract] Problem
> Given a **directed acyclic graph** with `V` vertices (`0` to `V - 1`) as an adjacency list `adj`, return any **topological order**: an ordering of all vertices such that for every edge `u → v`, `u` comes before `v`.

## Examples

> [!example] Example 1
> **Input:** `V = 4`, `adj = [[1, 2], [3], [3], []]`
> **Output:** `[0, 1, 2, 3]`
> **Explanation:** Edges 0→1, 0→2, 1→3, 2→3. `[0, 2, 1, 3]` is also valid.

> [!example] Example 2
> **Input:** `V = 6`, `adj = [[], [], [3], [1], [0, 1], [0, 2]]`
> **Output:** `[4, 5, 0, 2, 3, 1]`
> **Explanation:** Any order where 4 and 5 come before 0, 5 before 2, 2 before 3, and 3 and 4 before 1.

> [!example] Example 3
> **Input:** `V = 3`, `adj = [[], [], []]`
> **Output:** `[0, 1, 2]`
> **Explanation:** No edges: every permutation is valid.

## Constraints

- `1 <= V <= 10^4`
- `0 <= E <= 10^5`
- The graph is a DAG.

## Hints

> [!tip]- Hint 1
> A vertex with **no incoming edges** can safely go first. After placing it, remove its outgoing edges: new vertices may now have no incoming edges.

> [!tip]- Hint 2
> Track each vertex's **in-degree**. Start a queue with all in-degree-0 vertices; each time you pop one, decrement its neighbours' in-degrees and push any that reach 0.

## Brute Force

> [!note]- Pseudo Code
> ```
> removed = array of false
> order = []
> repeat V times:
>     for each vertex u not removed:
>         if no remaining (not removed) vertex has an edge to u:
>             order.append(u), removed[u] = true
>             break
> return order
> ```

> [!info] Complexity
> **Time:** `O(V · (V + E))` · **Space:** `O(V)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> topoSort(int V, vector<vector<int>>& adj) {
>         vector<bool> removed(V, false);
>         vector<int> order;
>         for (int step = 0; step < V; step++) {
>             for (int u = 0; u < V; u++) {
>                 if (removed[u]) continue;
>                 bool hasIncoming = false;  // rescan every edge each time
>                 for (int w = 0; w < V && !hasIncoming; w++)
>                     if (!removed[w])
>                         for (int v : adj[w]) if (v == u) { hasIncoming = true; break; }
>                 if (!hasIncoming) { order.push_back(u); removed[u] = true; break; }
>             }
>         }
>         return order;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> indegree[v] = number of edges into v
> queue = all v with indegree[v] == 0
> order = []
> while queue not empty:
>     u = queue.pop_front(); order.append(u)
>     for v in adj[u]:
>         indegree[v] -= 1
>         if indegree[v] == 0: queue.push(v)
> return order
> ```

> [!info] Complexity
> **Time:** `O(V + E)` · **Space:** `O(V)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> topoSort(int V, vector<vector<int>>& adj) {
>         vector<int> indegree(V, 0), order;
>         for (int u = 0; u < V; u++)
>             for (int v : adj[u]) indegree[v]++;
>         queue<int> q;
>         for (int u = 0; u < V; u++)
>             if (indegree[u] == 0) q.push(u);
>         while (!q.empty()) {
>             int u = q.front(); q.pop();
>             order.push_back(u);
>             for (int v : adj[u])
>                 if (--indegree[v] == 0) q.push(v);  // all prerequisites placed
>         }
>         return order;
>     }
> };
> ```

---
[[200-permutation-sequence|← Prev]] · [[00-index|All Problems]] · [[202-matrix-median|Next →]]
