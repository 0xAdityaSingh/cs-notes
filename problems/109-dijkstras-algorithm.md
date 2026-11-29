---
number: 109
title: "Dijkstra's Algorithm"
difficulty: Core
topics: [Graphs, Shortest Path]
tags: [dsa, graphs, shortest-path]
status: todo
---
# Dijkstra's Algorithm

<span class="badge core">Core</span> <span class="badge topic">Graphs</span> <span class="badge topic">Shortest Path</span>

> [!abstract] Problem
> Given a weighted, undirected graph with `V` vertices (`0` to `V - 1`) as an adjacency list, where `adj[u]` holds pairs `(v, w)` for an edge `u - v` of weight `w`, and a source `S`, return the **shortest distance from `S` to every vertex**.
> - All weights are non-negative.
> - Use `-1` for vertices that can't be reached.

## Examples

> [!example] Example 1
> **Input:** `V = 3`, edges `0-1 (1)`, `0-2 (6)`, `1-2 (3)`, `S = 0`
> **Output:** `[0, 1, 4]`
> **Explanation:** `0 → 1 → 2` costs `1 + 3 = 4`, cheaper than the direct edge of 6.

> [!example] Example 2
> **Input:** `V = 2`, edges `0-1 (9)`, `S = 1`
> **Output:** `[9, 0]`

> [!example] Example 3
> **Input:** `V = 3`, edges `0-1 (5)`, `S = 0`
> **Output:** `[0, 5, -1]`
> **Explanation:** Vertex 2 is isolated.

## Constraints

- `1 <= V <= 10^4`
- `0 <= w <= 1000`
- No negative weights.

## Hints

> [!tip]- Hint 1
> Repeatedly pick the unvisited vertex with the smallest known distance, mark it final, and relax its edges. Finding that vertex by scanning an array costs O(V) each time.

> [!tip]- Hint 2
> Keep candidates in a **min-heap** of `(distance, vertex)`. Skip entries whose distance is stale (larger than the best already recorded).

## Brute Force

> [!note]- Pseudo Code
> ```
> dist = [inf] * V, dist[S] = 0, done = [false] * V
> repeat V times:
>     u = unvisited vertex with smallest dist (linear scan)
>     if dist[u] is inf: break
>     done[u] = true
>     for (v, w) in adj[u]:
>         dist[v] = min(dist[v], dist[u] + w)
> replace inf with -1
> ```

> [!info] Complexity
> **Time:** `O(V² + E)` · **Space:** `O(V)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> dijkstra(int V, vector<vector<pair<int, int>>>& adj, int S) {
>         const int INF = INT_MAX;
>         vector<int> dist(V, INF);
>         vector<bool> done(V, false);
>         dist[S] = 0;
>         for (int iter = 0; iter < V; iter++) {
>             int u = -1;
>             for (int i = 0; i < V; i++)  // closest unfinished vertex, by linear scan
>                 if (!done[i] && (u < 0 || dist[i] < dist[u])) u = i;
>             if (u < 0 || dist[u] == INF) break;
>             done[u] = true;
>             for (auto [v, w] : adj[u])
>                 if (dist[u] + w < dist[v]) dist[v] = dist[u] + w;
>         }
>         for (int& d : dist) if (d == INF) d = -1;
>         return dist;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dist = [inf] * V, dist[S] = 0
> heap = min-heap with (0, S)
> while heap not empty:
>     (d, u) = pop min
>     if d > dist[u]: continue          // stale entry
>     for (v, w) in adj[u]:
>         if d + w < dist[v]: dist[v] = d + w; push (dist[v], v)
> replace inf with -1
> ```

> [!info] Complexity
> **Time:** `O((V + E) log V)` · **Space:** `O(V + E)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> dijkstra(int V, vector<vector<pair<int, int>>>& adj, int S) {
>         vector<int> dist(V, INT_MAX);
>         priority_queue<pair<int, int>, vector<pair<int, int>>, greater<>> pq;  // (distance, vertex)
>         dist[S] = 0;
>         pq.push({0, S});
>         while (!pq.empty()) {
>             auto [d, u] = pq.top(); pq.pop();
>             if (d > dist[u]) continue;  // an older, longer entry for u
>             for (auto [v, w] : adj[u])
>                 if (d + w < dist[v]) { dist[v] = d + w; pq.push({dist[v], v}); }
>         }
>         for (int& x : dist) if (x == INT_MAX) x = -1;
>         return dist;
>     }
> };
> ```

---
[[108-longest-increasing-path-in-a-matrix|← Prev]] · [[00-index|All Problems]] · [[110-segregate-odd-and-even-nodes-in-linked-list|Next →]]
