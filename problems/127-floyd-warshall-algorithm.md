---
number: 127
title: "Floyd Warshall Algorithm"
difficulty: Pro
topics: [Graphs, Shortest Paths]
tags: [dsa, graphs, shortest-paths]
status: todo
---
# Floyd Warshall Algorithm

<span class="badge pro">Pro</span> <span class="badge topic">Graphs</span> <span class="badge topic">Shortest Paths</span>

> [!abstract] Problem
> You're given a directed weighted graph as an `n x n` matrix `dist`, where `dist[i][j]` is the edge weight from `i` to `j`, or `-1` if there's no edge (`dist[i][i] = 0`).
>
> Update the matrix **in place** so that `dist[i][j]` is the **shortest path distance** from `i` to `j`, or `-1` if `j` is unreachable from `i`. Weights can be negative, but there are no negative cycles.

## Examples

> [!example] Example 1
> **Input:** `dist = [[0,1,43],[1,0,6],[-1,-1,0]]`
> **Output:** `[[0,1,7],[1,0,6],[-1,-1,0]]`
> **Explanation:** 0 → 1 → 2 costs 1 + 6 = 7, cheaper than the direct 43.

> [!example] Example 2
> **Input:** `dist = [[0,25],[-1,0]]`
> **Output:** `[[0,25],[-1,0]]`
> **Explanation:** Node 0 can't be reached from node 1.

> [!example] Example 3
> **Input:** `dist = [[0,4,-1],[-1,0,-2],[-1,-1,0]]`
> **Output:** `[[0,4,2],[-1,0,-2],[-1,-1,0]]`
> **Explanation:** A negative edge: 0 → 1 → 2 costs 4 + (−2) = 2.

## Constraints

- `1 <= n <= 100`
- `-1000 <= dist[i][j] <= 1000` for existing edges
- No negative cycles.

## Hints

> [!tip]- Hint 1
> Running a single-source algorithm (like Bellman-Ford) from every vertex works, but costs O(V²·E).

> [!tip]- Hint 2
> Dynamic programming over **intermediate vertices**: after considering vertex `k`, `dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])`. Do it for every `k` in the outer loop.

## Brute Force

> [!note]- Pseudo Code
> ```
> for each source s:
>     d = [INF] * n; d[s] = 0
>     repeat n - 1 times:                 // Bellman-Ford
>         for each edge (u, v, w): d[v] = min(d[v], d[u] + w)
>     copy d into row s (INF -> -1)
> ```

> [!info] Complexity
> **Time:** `O(V² · E) = O(V⁴) for dense graphs` · **Space:** `O(V)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     void shortestDistance(vector<vector<int>>& dist) {
>         int n = dist.size();
>         const long long INF = LLONG_MAX / 4;
>         vector<array<int, 3>> edges;
>         for (int u = 0; u < n; u++)
>             for (int v = 0; v < n; v++)
>                 if (u != v && dist[u][v] != -1) edges.push_back({u, v, dist[u][v]});
>         vector<vector<int>> res(n, vector<int>(n, -1));
>         for (int s = 0; s < n; s++) {  // Bellman-Ford from every source
>             vector<long long> d(n, INF);
>             d[s] = 0;
>             for (int r = 0; r < n - 1; r++)
>                 for (auto& e : edges)
>                     if (d[e[0]] != INF) d[e[1]] = min(d[e[1]], d[e[0]] + e[2]);
>             for (int v = 0; v < n; v++) res[s][v] = d[v] == INF ? -1 : (int)d[v];
>         }
>         dist = res;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> replace -1 with INF (except the diagonal)
> for k in 0..n-1:
>     for i in 0..n-1:
>         for j in 0..n-1:
>             if dist[i][k] + dist[k][j] < dist[i][j]: dist[i][j] = dist[i][k] + dist[k][j]
> replace INF back with -1
> ```

> [!info] Complexity
> **Time:** `O(V³)` · **Space:** `O(1) extra (in place)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     void shortestDistance(vector<vector<int>>& dist) {
>         int n = dist.size();
>         const int INF = 1e9;
>         for (auto& row : dist)
>             for (int& x : row) if (x == -1) x = INF;
>         for (int k = 0; k < n; k++)          // allow k as an intermediate vertex
>             for (int i = 0; i < n; i++)
>                 for (int j = 0; j < n; j++)
>                     if (dist[i][k] < INF && dist[k][j] < INF)
>                         dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j]);
>         for (auto& row : dist)
>             for (int& x : row) if (x >= INF) x = -1;
>     }
> };
> ```

---
[[126-encode-and-decode-strings|← Prev]] · [[00-index|All Problems]] · [[128-subsets-ii|Next →]]
