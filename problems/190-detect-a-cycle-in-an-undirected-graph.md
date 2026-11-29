---
number: 190
title: "Detect a Cycle in an Undirected Graph"
difficulty: Core
topics: [Graphs]
tags: [dsa, graphs]
status: todo
---
# Detect a Cycle in an Undirected Graph

<span class="badge core">Core</span> <span class="badge topic">Graphs</span>

> [!abstract] Problem
> Given an undirected graph with `V` vertices (`0` to `V - 1`) as an adjacency list `adj`, return `true` if it contains a **cycle**.
> - The graph may be disconnected. There are no self-loops or repeated edges.

## Examples

> [!example] Example 1
> **Input:** `V = 5`, edges `0-1, 1-2, 2-3, 3-4, 4-1`
> **Output:** `true`
> **Explanation:** `1 → 2 → 3 → 4 → 1` is a cycle.

> [!example] Example 2
> **Input:** `V = 4`, edges `0-1, 1-2, 2-3`
> **Output:** `false`
> **Explanation:** A simple path.

> [!example] Example 3
> **Input:** `V = 1`, no edges
> **Output:** `false`
> **Explanation:** A single vertex.

## Constraints

- `1 <= V <= 10^5`
- `0 <= E <= 10^5`

## Hints

> [!tip]- Hint 1
> An edge `u-v` lies on a cycle exactly when `u` can still reach `v` after that edge is removed.

> [!tip]- Hint 2
> Traverse each component with BFS/DFS remembering each node's **parent**. Meeting an already-visited neighbour that isn't your parent means a cycle.

## Brute Force

> [!note]- Pseudo Code
> ```
> for each edge (u, v) with u < v:
>     if v is reachable from u without using edge (u, v):   // BFS
>         return true
> return false
> ```

> [!info] Complexity
> **Time:** `O(E · (V + E))` · **Space:** `O(V)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     bool reachable(int src, int dst, int bu, int bv, vector<vector<int>>& adj) {
>         vector<bool> seen(adj.size(), false);
>         queue<int> q; q.push(src); seen[src] = true;
>         while (!q.empty()) {
>             int x = q.front(); q.pop();
>             if (x == dst) return true;
>             for (int y : adj[x]) {
>                 if ((x == bu && y == bv) || (x == bv && y == bu)) continue;  // the removed edge
>                 if (!seen[y]) { seen[y] = true; q.push(y); }
>             }
>         }
>         return false;
>     }
> public:
>     bool isCycle(int V, vector<vector<int>>& adj) {
>         for (int u = 0; u < V; u++)
>             for (int v : adj[u])
>                 if (u < v && reachable(u, v, u, v, adj)) return true;
>         return false;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> visited = all false
> for each vertex s not visited:
>     BFS from s storing (node, parent)
>     for each neighbour nb of node:
>         if not visited: mark, push (nb, node)
>         else if nb != parent: return true
> return false
> ```

> [!info] Complexity
> **Time:** `O(V + E)` · **Space:** `O(V)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool isCycle(int V, vector<vector<int>>& adj) {
>         vector<bool> visited(V, false);
>         for (int s = 0; s < V; s++) {
>             if (visited[s]) continue;
>             queue<pair<int, int>> q;  // {node, parent}
>             q.push({s, -1}); visited[s] = true;
>             while (!q.empty()) {
>                 auto [x, parent] = q.front(); q.pop();
>                 for (int y : adj[x]) {
>                     if (!visited[y]) { visited[y] = true; q.push({y, x}); }
>                     else if (y != parent) return true;  // reached by another route
>                 }
>             }
>         }
>         return false;
>     }
> };
> ```

---
[[189-reverse-every-word-in-a-string|← Prev]] · [[00-index|All Problems]] · [[191-longest-word-with-all-prefixes|Next →]]
