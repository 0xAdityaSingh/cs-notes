---
number: 118
title: "Bellman-Ford Algorithm"
difficulty: Pro
topics: [Graphs, Shortest Path]
tags: [dsa, graphs, shortest-path]
status: todo
---
# Bellman-Ford Algorithm

<span class="badge pro">Pro</span> <span class="badge topic">Graphs</span> <span class="badge topic">Shortest Path</span>

> [!abstract] Problem
> Given a directed weighted graph with `V` vertices (`0…V-1`), a list of `edges[i] = [u, v, w]` (weights may be **negative**) and a source `S`, return the shortest distance from `S` to every vertex.
> - Use `100000000` (1e8) for vertices that can't be reached.
> - If the graph contains a **negative cycle reachable from `S`**, return `[-1]`.

## Examples

> [!example] Example 1
> **Input:** `V = 3`, `edges = [[0, 1, 5], [1, 0, 3], [1, 2, -1], [2, 0, 1]]`, `S = 2`
> **Output:** `[1, 6, 0]`
> **Explanation:** `2 → 0` costs 1, then `0 → 1` costs 5.

> [!example] Example 2
> **Input:** `V = 3`, `edges = [[0, 1, 2]]`, `S = 0`
> **Output:** `[0, 2, 100000000]`
> **Explanation:** Vertex 2 is unreachable.

> [!example] Example 3
> **Input:** `V = 2`, `edges = [[0, 1, -1], [1, 0, -2]]`, `S = 0`
> **Output:** `[-1]`
> **Explanation:** The cycle `0 → 1 → 0` has total weight -3, so distances keep dropping forever.

## Constraints

- `1 <= V <= 500`
- `1 <= E <= V·(V-1)`
- `-1000 <= w <= 1000`

## Hints

> [!tip]- Hint 1
> A shortest path without cycles uses at most `V - 1` edges, so relaxing **every** edge `V - 1` times is enough to settle all distances.

> [!tip]- Hint 2
> Run one extra round: if any edge can still be relaxed, a negative cycle is reachable. You can also stop early as soon as a full round changes nothing.

## Brute Force

> [!note]- Pseudo Code
> ```
> dist = [INF] * V, dist[S] = 0
> repeat V - 1 times:               // always all rounds
>     for (u, v, w) in edges:
>         if dist[u] != INF and dist[u] + w < dist[v]: dist[v] = dist[u] + w
> for (u, v, w) in edges:
>     if dist[u] != INF and dist[u] + w < dist[v]: return [-1]
> return dist
> ```

> [!info] Complexity
> **Time:** `O(V · E)` · **Space:** `O(V)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> bellmanFord(int V, vector<vector<int>>& edges, int S) {
>         const int INF = 100000000;
>         vector<int> dist(V, INF);
>         dist[S] = 0;
>         for (int round = 0; round < V - 1; round++)  // every round, even if nothing changes
>             for (auto& e : edges)
>                 if (dist[e[0]] != INF && dist[e[0]] + e[2] < dist[e[1]]) dist[e[1]] = dist[e[0]] + e[2];
>         for (auto& e : edges)
>             if (dist[e[0]] != INF && dist[e[0]] + e[2] < dist[e[1]]) return {-1};
>         return dist;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dist = [INF] * V, dist[S] = 0
> for round from 1 to V:
>     changed = false
>     for (u, v, w) in edges:
>         if dist[u] != INF and dist[u] + w < dist[v]:
>             dist[v] = dist[u] + w, changed = true
>     if not changed: return dist      // settled early
>     if round == V: return [-1]       // still relaxing in round V: negative cycle
> ```

> [!info] Complexity
> **Time:** `O(V · E) worst, often far fewer rounds` · **Space:** `O(V)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> bellmanFord(int V, vector<vector<int>>& edges, int S) {
>         const int INF = 100000000;
>         vector<int> dist(V, INF);
>         dist[S] = 0;
>         for (int round = 1; round <= V; round++) {
>             bool changed = false;
>             for (auto& e : edges)
>                 if (dist[e[0]] != INF && dist[e[0]] + e[2] < dist[e[1]]) { dist[e[1]] = dist[e[0]] + e[2]; changed = true; }
>             if (!changed) return dist;        // nothing moved: distances are final
>             if (round == V) return {-1};      // a V-th improvement means a negative cycle
>         }
>         return dist;
>     }
> };
> ```

---
[[117-minimum-number-of-bracket-reversals-to-make-an-expression-balanced|← Prev]] · [[00-index|All Problems]] · [[119-majority-element-ii|Next →]]
