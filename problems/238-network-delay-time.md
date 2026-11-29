---
number: 238
title: "Network Delay Time"
difficulty: Core
topics: [Graphs, Shortest Path]
tags: [dsa, graphs, shortest-path]
status: todo
---
# Network Delay Time

<span class="badge core">Core</span> <span class="badge topic">Graphs</span> <span class="badge topic">Shortest Path</span>

> [!abstract] Problem
> A network has `n` nodes labelled `1` to `n`. `times[i] = [u, v, w]` means a signal sent from `u` reaches `v` after `w` time units (a **directed** edge).
>
> A signal is sent from node `k`. Return the **minimum time** for all `n` nodes to receive it, or `-1` if some node can never receive it.

## Examples

> [!example] Example 1
> **Input:** `times = [[2,1,1],[2,3,1],[3,4,1]]`, `n = 4`, `k = 2`
> **Output:** `2`
> **Explanation:** Nodes 1 and 3 get it at time 1, node 4 at time 2.

> [!example] Example 2
> **Input:** `times = [[1,2,1]]`, `n = 2`, `k = 1`
> **Output:** `1`

> [!example] Example 3
> **Input:** `times = [[1,2,1]]`, `n = 2`, `k = 2`
> **Output:** `-1`
> **Explanation:** No edge leaves node 2, so node 1 never receives the signal.

## Constraints

- `1 <= k <= n <= 100`
- `1 <= times.length <= 6000`
- `1 <= w <= 100`
- All `(u, v)` pairs are unique.

## Hints

> [!tip]- Hint 1
> The answer is the largest shortest-path distance from `k` to any node. All weights are positive.

> [!tip]- Hint 2
> Use **Dijkstra's algorithm** with a min-heap. If any node's distance is still infinite at the end, return -1.

## Brute Force

> [!note]- Pseudo Code
> ```
> dist = [infinity] * (n + 1), dist[k] = 0
> repeat n - 1 times:                       // Bellman-Ford
>     for each edge (u, v, w):
>         if dist[u] + w < dist[v]: dist[v] = dist[u] + w
> answer = max(dist[1..n])
> return answer is infinity ? -1 : answer
> ```

> [!info] Complexity
> **Time:** `O(n · E)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int networkDelayTime(vector<vector<int>>& times, int n, int k) {
>         const int INF = INT_MAX / 2;
>         vector<int> dist(n + 1, INF);
>         dist[k] = 0;
>         for (int round = 1; round < n; round++)          // relax every edge n-1 times
>             for (auto& e : times)
>                 if (dist[e[0]] + e[2] < dist[e[1]]) dist[e[1]] = dist[e[0]] + e[2];
>         int best = *max_element(dist.begin() + 1, dist.end());
>         return best >= INF ? -1 : best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> build adjacency list
> dist = [infinity] * (n + 1), dist[k] = 0
> heap = [(0, k)]
> while heap not empty:
>     (d, u) = heap.pop_min()
>     if d > dist[u]: continue           // stale entry
>     for (v, w) in adj[u]:
>         if d + w < dist[v]: dist[v] = d + w; heap.push((dist[v], v))
> answer = max(dist[1..n])
> return answer is infinity ? -1 : answer
> ```

> [!info] Complexity
> **Time:** `O(E log n)` · **Space:** `O(n + E)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int networkDelayTime(vector<vector<int>>& times, int n, int k) {
>         vector<vector<pair<int, int>>> adj(n + 1);
>         for (auto& e : times) adj[e[0]].push_back({e[1], e[2]});
>         const int INF = INT_MAX;
>         vector<int> dist(n + 1, INF);
>         dist[k] = 0;
>         priority_queue<pair<int, int>, vector<pair<int, int>>, greater<>> pq;
>         pq.push({0, k});
>         while (!pq.empty()) {
>             auto [d, u] = pq.top(); pq.pop();
>             if (d > dist[u]) continue;  // already found a shorter path
>             for (auto [v, w] : adj[u])
>                 if (d + w < dist[v]) { dist[v] = d + w; pq.push({dist[v], v}); }
>         }
>         int best = *max_element(dist.begin() + 1, dist.end());
>         return best == INF ? -1 : best;
>     }
> };
> ```

---
[[237-left-rotate-array-by-k-places|← Prev]] · [[00-index|All Problems]] · [[239-children-sum-property-in-binary-tree|Next →]]
