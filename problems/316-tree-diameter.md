---
number: 316
title: "Tree Diameter"
difficulty: Core
topics: [General & N-ary Trees, Graphs, BFS]
tags: [dsa, general-n-ary-trees, graphs, bfs]
status: todo
---
# Tree Diameter

<span class="badge core">Core</span> <span class="badge topic">General & N-ary Trees</span> <span class="badge topic">Graphs</span> <span class="badge topic">BFS</span>

> [!abstract] Problem
> An undirected tree has `n` nodes labelled `0` to `n - 1` and is given as a list of `edges` (`n = edges.length + 1`). Return the tree's **diameter**: the number of **edges** on the longest path between any two nodes.

## Examples

> [!example] Example 1
> **Input:** `edges = [[0,1], [0,2]]`
> **Output:** `2`
> **Explanation:** Path `1 – 0 – 2`.

> [!example] Example 2
> **Input:** `edges = [[0,1], [1,2], [2,3], [1,4], [4,5]]`
> **Output:** `4`
> **Explanation:** Path `3 – 2 – 1 – 4 – 5`.

> [!example] Example 3
> **Input:** `edges = []`
> **Output:** `0`
> **Explanation:** A single node.

## Constraints

- `0 <= edges.length < 10^4`
- `edges[i] = [u, v]`, `u != v`
- The edges form a tree.

## Hints

> [!tip]- Hint 1
> The farthest node from **any** start node is always one end of some longest path.

> [!tip]- Hint 2
> BFS from node 0 to find the farthest node `a`, then BFS from `a`; the largest distance found is the diameter.

## Brute Force

> [!note]- Pseudo Code
> ```
> build adjacency lists
> best = 0
> for every node s:
>     BFS from s, best = max(best, largest distance)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int farthest(int s, vector<vector<int>>& g) {
>         vector<int> dist(g.size(), -1);
>         queue<int> q; q.push(s); dist[s] = 0;
>         int far = 0;
>         while (!q.empty()) {
>             int u = q.front(); q.pop();
>             far = max(far, dist[u]);
>             for (int v : g[u]) if (dist[v] < 0) { dist[v] = dist[u] + 1; q.push(v); }
>         }
>         return far;
>     }
> public:
>     int treeDiameter(vector<vector<int>>& edges) {
>         int n = edges.size() + 1, best = 0;
>         vector<vector<int>> g(n);
>         for (auto& e : edges) { g[e[0]].push_back(e[1]); g[e[1]].push_back(e[0]); }
>         for (int s = 0; s < n; s++) best = max(best, farthest(s, g));  // BFS from every node
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> build adjacency lists
> (a, _) = BFS(0)          // a = farthest node from 0
> (_, d) = BFS(a)          // d = farthest distance from a
> return d
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     pair<int, int> bfs(int s, vector<vector<int>>& g) {  // {farthest node, its distance}
>         vector<int> dist(g.size(), -1);
>         queue<int> q; q.push(s); dist[s] = 0;
>         int node = s;
>         while (!q.empty()) {
>             int u = q.front(); q.pop();
>             if (dist[u] > dist[node]) node = u;
>             for (int v : g[u]) if (dist[v] < 0) { dist[v] = dist[u] + 1; q.push(v); }
>         }
>         return {node, dist[node]};
>     }
> public:
>     int treeDiameter(vector<vector<int>>& edges) {
>         int n = edges.size() + 1;
>         vector<vector<int>> g(n);
>         for (auto& e : edges) { g[e[0]].push_back(e[1]); g[e[1]].push_back(e[0]); }
>         int a = bfs(0, g).first;   // one end of a longest path
>         return bfs(a, g).second;
>     }
> };
> ```

---
[[315-closest-binary-search-tree-value|← Prev]] · [[00-index|All Problems]] · [[317-distance-of-nearest-cell-having-one|Next →]]
