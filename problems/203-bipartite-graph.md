---
number: 203
title: "Bipartite Graph"
difficulty: Core
topics: [Graphs, BFS]
tags: [dsa, graphs, bfs]
status: todo
---
# Bipartite Graph

<span class="badge core">Core</span> <span class="badge topic">Graphs</span> <span class="badge topic">BFS</span>

> [!abstract] Problem
> Given an undirected graph with `n` nodes as an adjacency list `graph`, return `true` if it is **bipartite**: its nodes can be split into two groups so that every edge connects nodes from different groups.
> - The graph may be disconnected.

## Examples

> [!example] Example 1
> **Input:** `graph = [[1, 3], [0, 2], [1, 3], [0, 2]]`
> **Output:** `true`
> **Explanation:** Groups `{0, 2}` and `{1, 3}`: the 4-cycle alternates.

> [!example] Example 2
> **Input:** `graph = [[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]]`
> **Output:** `false`
> **Explanation:** Nodes 0, 1, 2 form a triangle; an odd cycle can't be 2-coloured.

> [!example] Example 3
> **Input:** `graph = [[], [2], [1]]`
> **Output:** `true`
> **Explanation:** Node 0 is isolated; the edge 1–2 is fine.

## Constraints

- `1 <= n <= 100`
- No self-loops or parallel edges; the graph is undirected.

## Hints

> [!tip]- Hint 1
> Bipartite means **2-colourable**: give each node colour 0 or 1 so no edge joins two nodes of the same colour. A graph is bipartite exactly when it has no odd-length cycle.

> [!tip]- Hint 2
> Colour greedily with **BFS**: colour a start node 0, colour its neighbours 1, their neighbours 0, and so on. If you ever see an edge between two same-coloured nodes, it isn't bipartite. Repeat for every uncoloured node (disconnected graphs).

## Brute Force

> [!note]- Pseudo Code
> ```
> for mask from 0 to 2^n - 1:          // colour of node i = bit i
>     ok = true
>     for every edge (u, v):
>         if bit u of mask == bit v of mask: ok = false
>     if ok: return true
> return false
> ```

> [!info] Complexity
> **Time:** `O(2^n · (n + E)), only usable for tiny n` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool isBipartite(vector<vector<int>>& graph) {
>         int n = graph.size();
>         for (long long mask = 0; mask < (1LL << n); mask++) {  // try every 2-colouring
>             bool ok = true;
>             for (int u = 0; u < n && ok; u++)
>                 for (int v : graph[u])
>                     if (((mask >> u) & 1) == ((mask >> v) & 1)) { ok = false; break; }
>             if (ok) return true;
>         }
>         return false;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> colour = array of -1
> for each node s with colour[s] == -1:
>     colour[s] = 0, queue = [s]
>     while queue not empty:
>         u = queue.pop_front()
>         for v in graph[u]:
>             if colour[v] == -1: colour[v] = 1 - colour[u], queue.push(v)
>             else if colour[v] == colour[u]: return false
> return true
> ```

> [!info] Complexity
> **Time:** `O(n + E)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool isBipartite(vector<vector<int>>& graph) {
>         int n = graph.size();
>         vector<int> colour(n, -1);
>         for (int s = 0; s < n; s++) {
>             if (colour[s] != -1) continue;  // new component
>             colour[s] = 0;
>             queue<int> q; q.push(s);
>             while (!q.empty()) {
>                 int u = q.front(); q.pop();
>                 for (int v : graph[u]) {
>                     if (colour[v] == -1) { colour[v] = 1 - colour[u]; q.push(v); }
>                     else if (colour[v] == colour[u]) return false;  // same colour across an edge
>                 }
>             }
>         }
>         return true;
>     }
> };
> ```

---
[[202-matrix-median|← Prev]] · [[00-index|All Problems]] · [[204-zig-zag-or-spiral-traversal|Next →]]
