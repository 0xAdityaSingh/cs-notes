---
number: 184
title: "M Coloring Problem"
difficulty: Pro
topics: [Recursion & Backtracking, Graphs]
tags: [dsa, recursion-backtracking, graphs]
status: todo
---
# M Coloring Problem

<span class="badge pro">Pro</span> <span class="badge topic">Recursion & Backtracking</span> <span class="badge topic">Graphs</span>

> [!abstract] Problem
> Given an undirected graph with `n` vertices (`0` to `n − 1`) as an edge list `edges`, and an integer `m`, return `true` if the vertices can be coloured with **at most `m` colours** so that no edge joins two vertices of the same colour.

## Examples

> [!example] Example 1
> **Input:** `n = 4`, `edges = [[0,1],[1,2],[2,3],[3,0],[0,2]]`, `m = 3`
> **Output:** `true`
> **Explanation:** For example colours 1, 2, 3, 2.

> [!example] Example 2
> **Input:** `n = 3`, `edges = [[0,1],[1,2],[0,2]]`, `m = 2`
> **Output:** `false`
> **Explanation:** A triangle needs 3 colours.

> [!example] Example 3
> **Input:** `n = 3`, `edges = []`, `m = 1`
> **Output:** `true`
> **Explanation:** No edges: one colour is enough.

## Constraints

- `1 <= n <= 20`
- `0 <= edges.length <= n(n-1)/2`
- `1 <= m <= n`

## Hints

> [!tip]- Hint 1
> Trying all `m^n` colourings and checking each is correct but explodes quickly.

> [!tip]- Hint 2
> Colour vertices one at a time and only try colours that **no already-coloured neighbour** uses. Backtrack as soon as a vertex has no valid colour.

## Brute Force

> [!note]- Pseudo Code
> ```
> for every assignment of colours 0..m-1 to the n vertices (m^n of them):
>     if no edge (u, v) has colour[u] == colour[v]: return true
> return false
> ```

> [!info] Complexity
> **Time:** `O(m^n · E)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool graphColoring(vector<vector<int>>& edges, int m, int n) {
>         vector<int> color(n, 0);
>         while (true) {
>             bool valid = true;
>             for (auto& e : edges) if (color[e[0]] == color[e[1]]) { valid = false; break; }
>             if (valid) return true;
>             int i = 0;  // next assignment: count in base m
>             while (i < n && ++color[i] == m) color[i++] = 0;
>             if (i == n) return false;  // wrapped around: tried all m^n
>         }
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> adj = adjacency list from edges
> solve(u):
>     if u == n: return true
>     for c in 1..m:
>         if no neighbour of u has colour c:
>             colour[u] = c
>             if solve(u + 1): return true
>             colour[u] = 0
>     return false
> return solve(0)
> ```

> [!info] Complexity
> **Time:** `O(m^n) worst case, heavily pruned in practice` · **Space:** `O(n + E)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     bool solve(int u, int n, int m, vector<vector<int>>& adj, vector<int>& color) {
>         if (u == n) return true;
>         for (int c = 1; c <= m; c++) {
>             bool clash = false;
>             for (int v : adj[u]) if (color[v] == c) { clash = true; break; }
>             if (clash) continue;          // prune: this colour already breaks an edge
>             color[u] = c;
>             if (solve(u + 1, n, m, adj, color)) return true;
>             color[u] = 0;
>         }
>         return false;
>     }
> public:
>     bool graphColoring(vector<vector<int>>& edges, int m, int n) {
>         vector<vector<int>> adj(n);
>         for (auto& e : edges) { adj[e[0]].push_back(e[1]); adj[e[1]].push_back(e[0]); }
>         vector<int> color(n, 0);
>         return solve(0, n, m, adj, color);
>     }
> };
> ```

---
[[183-delete-node-in-a-linked-list-o-1|← Prev]] · [[00-index|All Problems]] · [[185-find-nth-root-of-a-number|Next →]]
