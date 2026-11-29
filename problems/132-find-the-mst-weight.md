---
number: 132
title: "Find the MST Weight"
difficulty: Core
topics: [Graphs, Minimum Spanning Tree]
tags: [dsa, graphs, minimum-spanning-tree]
status: todo
---
# Find the MST Weight

<span class="badge core">Core</span> <span class="badge topic">Graphs</span> <span class="badge topic">Minimum Spanning Tree</span>

> [!abstract] Problem
> Given a connected, undirected, weighted graph with `V` vertices (0 to `V-1`) and a list of `edges` where `edges[i] = [u, v, w]`, return the total weight of its **minimum spanning tree** (MST): a subset of edges connecting all vertices with the smallest possible total weight.

## Examples

> [!example] Example 1
> **Input:** `V = 3`, `edges = [[0,1,5],[1,2,3],[0,2,1]]`
> **Output:** `4`
> **Explanation:** Take edges 0–2 (1) and 1–2 (3).

> [!example] Example 2
> **Input:** `V = 4`, `edges = [[0,1,10],[0,2,6],[0,3,5],[1,3,15],[2,3,4]]`
> **Output:** `19`
> **Explanation:** Edges 2–3 (4), 0–3 (5) and 0–1 (10).

> [!example] Example 3
> **Input:** `V = 1`, `edges = []`
> **Output:** `0`
> **Explanation:** A single vertex needs no edges.

## Constraints

- `1 <= V <= 1000`
- `V - 1 <= edges.length <= V·(V-1)/2`
- `1 <= w <= 1000`
- The graph is connected.

## Hints

> [!tip]- Hint 1
> Every MST algorithm grows the tree greedily: at each step add the **cheapest edge that doesn't create a cycle**.

> [!tip]- Hint 2
> **Kruskal:** sort edges by weight and add each one if its endpoints are in different components, tracked with a **Disjoint Set Union** (path compression + union by size).

## Brute Force

> [!note]- Pseudo Code
> ```
> Prim's algorithm with plain arrays:
> inTree = [false] * V; key = [INF] * V; key[0] = 0; total = 0
> repeat V times:
>     u = vertex not in tree with the smallest key      // O(V) scan
>     inTree[u] = true; total += key[u]
>     for each edge (u, v, w): if not inTree[v]: key[v] = min(key[v], w)
> return total
> ```

> [!info] Complexity
> **Time:** `O(V² + E)` · **Space:** `O(V + E)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int spanningTree(int V, vector<vector<int>>& edges) {
>         vector<vector<pair<int, int>>> adj(V);
>         for (auto& e : edges) { adj[e[0]].push_back({e[1], e[2]}); adj[e[1]].push_back({e[0], e[2]}); }
>         vector<int> key(V, INT_MAX);
>         vector<bool> inTree(V, false);
>         key[0] = 0;
>         int total = 0;
>         for (int it = 0; it < V; it++) {
>             int u = -1;
>             for (int v = 0; v < V; v++)  // linear scan for the cheapest vertex
>                 if (!inTree[v] && (u == -1 || key[v] < key[u])) u = v;
>             inTree[u] = true;
>             total += key[u];
>             for (auto [v, w] : adj[u])
>                 if (!inTree[v]) key[v] = min(key[v], w);
>         }
>         return total;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> Kruskal:
> sort edges by weight
> dsu = V singleton sets; total = 0
> for (u, v, w) in edges:
>     if find(u) != find(v):
>         union(u, v); total += w
> return total
> ```

> [!info] Complexity
> **Time:** `O(E log E)` · **Space:** `O(V)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     vector<int> parent, sz;
>     int find(int x) { return parent[x] == x ? x : parent[x] = find(parent[x]); }  // path compression
>     bool unite(int a, int b) {
>         a = find(a); b = find(b);
>         if (a == b) return false;
>         if (sz[a] < sz[b]) swap(a, b);
>         parent[b] = a; sz[a] += sz[b];  // union by size
>         return true;
>     }
> public:
>     int spanningTree(int V, vector<vector<int>>& edges) {
>         parent.resize(V); sz.assign(V, 1);
>         iota(parent.begin(), parent.end(), 0);
>         sort(edges.begin(), edges.end(), [](auto& a, auto& b) { return a[2] < b[2]; });
>         int total = 0;
>         for (auto& e : edges)
>             if (unite(e[0], e[1])) total += e[2];  // no cycle: keep the edge
>         return total;
>     }
> };
> ```

---
[[131-count-inversions|← Prev]] · [[00-index|All Problems]] · [[133-n-meetings-in-one-room|Next →]]
