---
number: 192
title: "Detect a Cycle in a Directed Graph"
difficulty: Core
topics: [Graphs]
tags: [dsa, graphs]
status: todo
---
# Detect a Cycle in a Directed Graph

<span class="badge core">Core</span> <span class="badge topic">Graphs</span>

> [!abstract] Problem
> Given a directed graph with `V` vertices (`0` to `V - 1`) as an adjacency list `adj` (edge `u → v` when `v` is in `adj[u]`), return `true` if it contains a **cycle**.

## Examples

> [!example] Example 1
> **Input:** `V = 4`, edges `0→1, 1→2, 2→3, 3→1`
> **Output:** `true`
> **Explanation:** `1 → 2 → 3 → 1`.

> [!example] Example 2
> **Input:** `V = 3`, edges `0→1, 1→2`
> **Output:** `false`
> **Explanation:** A chain.

> [!example] Example 3
> **Input:** `V = 2`, edges `0→1, 1→0`
> **Output:** `true`
> **Explanation:** Two nodes pointing at each other.

## Constraints

- `1 <= V <= 10^5`
- `0 <= E <= 10^5`

## Hints

> [!tip]- Hint 1
> A node is on a cycle if a path leaving it can come back to it.

> [!tip]- Hint 2
> **Kahn's algorithm**: repeatedly remove nodes with in-degree 0. If some nodes are never removed, they're stuck on a cycle.

## Brute Force

> [!note]- Pseudo Code
> ```
> for each vertex s:
>     DFS/BFS from the neighbours of s
>     if s is reached again: return true
> return false
> ```

> [!info] Complexity
> **Time:** `O(V · (V + E))` · **Space:** `O(V)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool isCyclic(int V, vector<vector<int>>& adj) {
>         for (int s = 0; s < V; s++) {
>             vector<bool> seen(V, false);
>             queue<int> q;
>             for (int y : adj[s]) if (!seen[y]) { seen[y] = true; q.push(y); }
>             while (!q.empty()) {
>                 int x = q.front(); q.pop();
>                 if (x == s) return true;  // came back to the start
>                 for (int y : adj[x]) if (!seen[y]) { seen[y] = true; q.push(y); }
>             }
>         }
>         return false;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> indegree[v] = number of edges into v
> queue = all vertices with indegree 0
> removed = 0
> while queue not empty:
>     x = pop, removed += 1
>     for y in adj[x]: if --indegree[y] == 0: push y
> return removed != V
> ```

> [!info] Complexity
> **Time:** `O(V + E)` · **Space:** `O(V)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool isCyclic(int V, vector<vector<int>>& adj) {
>         vector<int> indegree(V, 0);
>         for (int u = 0; u < V; u++) for (int v : adj[u]) indegree[v]++;
>         queue<int> q;
>         for (int v = 0; v < V; v++) if (indegree[v] == 0) q.push(v);
>         int removed = 0;
>         while (!q.empty()) {
>             int x = q.front(); q.pop(); removed++;
>             for (int y : adj[x]) if (--indegree[y] == 0) q.push(y);
>         }
>         return removed != V;  // leftovers are stuck on a cycle
>     }
> };
> ```

---
[[191-longest-word-with-all-prefixes|← Prev]] · [[00-index|All Problems]] · [[193-vertical-order-traversal|Next →]]
