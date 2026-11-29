---
number: 90
title: "Graph Valid Tree"
difficulty: Core
topics: [Graphs, Disjoint Set Union]
tags: [dsa, graphs, disjoint-set-union]
status: todo
---
# Graph Valid Tree

<span class="badge core">Core</span> <span class="badge topic">Graphs</span> <span class="badge topic">Disjoint Set Union</span>

> [!abstract] Problem
> You're given `n` nodes labelled `0` to `n - 1` and a list of undirected `edges`. Return `true` if these edges form a **valid tree**: the graph is **connected** and has **no cycles**.

## Examples

> [!example] Example 1
> **Input:** `n = 5`, `edges = [[0,1], [0,2], [0,3], [1,4]]`
> **Output:** `true`
> **Explanation:** Connected, 4 edges for 5 nodes, no cycle.

> [!example] Example 2
> **Input:** `n = 5`, `edges = [[0,1], [1,2], [2,3], [1,3], [1,4]]`
> **Output:** `false`
> **Explanation:** `1-2-3-1` is a cycle.

> [!example] Example 3
> **Input:** `n = 4`, `edges = [[0,1], [2,3]]`
> **Output:** `false`
> **Explanation:** Two separate components.

## Constraints

- `1 <= n <= 2000`
- `0 <= edges.length <= 5000`
- No self-loops or repeated edges.

## Hints

> [!tip]- Hint 1
> A tree on `n` nodes has exactly `n - 1` edges. If there are exactly `n - 1` edges and no cycle, it's automatically connected.

> [!tip]- Hint 2
> Use **Union-Find**: for each edge, if both ends already have the same root, the edge closes a cycle. Otherwise union them.

## Brute Force

> [!note]- Pseudo Code
> ```
> if len(edges) != n - 1: return false
> graph = empty adjacency list
> for (u, v) in edges:
>     if BFS in graph finds a path u -> v: return false   // edge would close a cycle
>     add edge u - v to graph
> return true
> ```

> [!info] Complexity
> **Time:** `O(E · (V + E))` · **Space:** `O(V + E)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     bool reach(vector<vector<int>>& g, int u, int v) {
>         vector<bool> seen(g.size(), false);
>         queue<int> q; q.push(u); seen[u] = true;
>         while (!q.empty()) {
>             int x = q.front(); q.pop();
>             if (x == v) return true;
>             for (int y : g[x]) if (!seen[y]) { seen[y] = true; q.push(y); }
>         }
>         return false;
>     }
> public:
>     bool validTree(int n, vector<vector<int>>& edges) {
>         if ((int)edges.size() != n - 1) return false;
>         vector<vector<int>> g(n);
>         for (auto& e : edges) {
>             if (reach(g, e[0], e[1])) return false;  // already connected: cycle
>             g[e[0]].push_back(e[1]);
>             g[e[1]].push_back(e[0]);
>         }
>         return true;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> if len(edges) != n - 1: return false
> parent[i] = i
> for (u, v) in edges:
>     if find(u) == find(v): return false   // cycle
>     union(u, v)
> return true
> ```

> [!info] Complexity
> **Time:** `O(E · α(n))` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     vector<int> parent;
>     int find(int x) { return parent[x] == x ? x : parent[x] = find(parent[x]); }
> public:
>     bool validTree(int n, vector<vector<int>>& edges) {
>         if ((int)edges.size() != n - 1) return false;  // tree needs exactly n-1 edges
>         parent.resize(n);
>         iota(parent.begin(), parent.end(), 0);
>         for (auto& e : edges) {
>             int a = find(e[0]), b = find(e[1]);
>             if (a == b) return false;  // edge closes a cycle
>             parent[a] = b;
>         }
>         return true;  // n-1 edges and acyclic => connected
>     }
> };
> ```

---
[[089-non-overlapping-intervals|← Prev]] · [[00-index|All Problems]] · [[091-koko-eating-bananas|Next →]]
