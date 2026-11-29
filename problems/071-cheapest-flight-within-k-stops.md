---
number: 71
title: "Cheapest Flights Within K Stops"
difficulty: Pro
topics: [Graphs, Shortest Path]
tags: [dsa, graphs, shortest-path]
status: todo
---
# Cheapest Flights Within K Stops

<span class="badge pro">Pro</span> <span class="badge topic">Graphs</span> <span class="badge topic">Shortest Path</span>

> [!abstract] Problem
> There are `n` cities connected by directed flights, where `flights[i] = [from, to, price]`. Return the **cheapest price** from `src` to `dst` using **at most `k` stops** (intermediate cities). If no such route exists, return `-1`.

## Examples

> [!example] Example 1
> **Input:** `n = 4`, `flights = [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]]`, `src = 0`, `dst = 3`, `k = 1`
> **Output:** `700`
> **Explanation:** 0 → 1 → 3 costs 700 with one stop. 0 → 1 → 2 → 3 costs 400 but needs two stops.

> [!example] Example 2
> **Input:** `n = 3`, `flights = [[0,1,100],[1,2,100],[0,2,500]]`, `src = 0`, `dst = 2`, `k = 1`
> **Output:** `200`

> [!example] Example 3
> **Input:** `n = 3`, `flights = [[0,1,100],[1,2,100],[0,2,500]]`, `src = 0`, `dst = 2`, `k = 0`
> **Output:** `500`
> **Explanation:** With zero stops only the direct flight is allowed.

## Constraints

- `1 <= n <= 100`
- `0 <= flights.length <= n·(n-1)/2`
- `1 <= price <= 10^4`
- `0 <= src, dst, k < n`, `src != dst`

## Hints

> [!tip]- Hint 1
> Plain Dijkstra finds the cheapest route but ignores the stop limit; a cheap route with too many stops can hide a valid one.

> [!tip]- Hint 2
> Use **Bellman-Ford limited to `k + 1` rounds**: each round relaxes every flight once using the previous round's costs, so after round `r` you have the cheapest prices using at most `r` flights.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = infinity
> dfs(city, cost, flightsUsed):
>     if city == dst: best = min(best, cost); return
>     if flightsUsed == k + 1: return
>     for each flight (city -> next, price):
>         dfs(next, cost + price, flightsUsed + 1)
> dfs(src, 0, 0)
> return best == infinity ? -1 : best
> ```

> [!info] Complexity
> **Time:** `O(E^(k+1)) paths` · **Space:** `O(k) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int best = INT_MAX;
>     void dfs(int city, int cost, int used, int dst, int k, vector<vector<pair<int, int>>>& g) {
>         if (city == dst) { best = min(best, cost); return; }
>         if (used == k + 1) return;
>         for (auto [next, price] : g[city]) dfs(next, cost + price, used + 1, dst, k, g);
>     }
> public:
>     int findCheapestPrice(int n, vector<vector<int>>& flights, int src, int dst, int k) {
>         vector<vector<pair<int, int>>> g(n);
>         for (auto& f : flights) g[f[0]].push_back({f[1], f[2]});
>         best = INT_MAX;
>         dfs(src, 0, 0, dst, k, g);   // tries every route with at most k + 1 flights
>         return best == INT_MAX ? -1 : best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> cost = array of infinity; cost[src] = 0
> repeat k + 1 times:
>     next = copy of cost
>     for each flight (u, v, p):
>         if cost[u] != infinity: next[v] = min(next[v], cost[u] + p)
>     cost = next
> return cost[dst] == infinity ? -1 : cost[dst]
> ```

> [!info] Complexity
> **Time:** `O(k · E)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int findCheapestPrice(int n, vector<vector<int>>& flights, int src, int dst, int k) {
>         vector<int> cost(n, INT_MAX);
>         cost[src] = 0;
>         for (int round = 0; round <= k; round++) {
>             vector<int> next = cost;   // relax from last round's values only
>             for (auto& f : flights)
>                 if (cost[f[0]] != INT_MAX) next[f[1]] = min(next[f[1]], cost[f[0]] + f[2]);
>             cost = next;
>         }
>         return cost[dst] == INT_MAX ? -1 : cost[dst];
>     }
> };
> ```

---
[[070-rotate-matrix-by-90-degrees|← Prev]] · [[00-index|All Problems]] · [[072-meeting-rooms|Next →]]
