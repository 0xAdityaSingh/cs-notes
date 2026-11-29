---
number: 212
title: "Kosaraju's Algorithm"
difficulty: Pro
topics: [Graphs, DFS]
tags: [dsa, graphs, dfs]
status: todo
---
# Kosaraju's Algorithm

<span class="badge pro">Pro</span> <span class="badge topic">Graphs</span> <span class="badge topic">DFS</span>

> [!abstract] Problem
> Given a **directed** graph with `V` vertices (`0` to `V - 1`) as an adjacency list `adj`, return the number of **strongly connected components** (SCCs). An SCC is a maximal set of vertices where every vertex can reach every other.

## Examples

> [!example] Example 1
> **Input:** `V = 5`, `adj = [[2, 3], [0], [1], [4], []]`
> **Output:** `3`
> **Explanation:** SCCs: `{0, 1, 2}`, `{3}`, `{4}`.

> [!example] Example 2
> **Input:** `V = 3`, `adj = [[1], [2], [0]]`
> **Output:** `1`
> **Explanation:** One cycle through all three.

> [!example] Example 3
> **Input:** `V = 4`, `adj = [[], [], [], []]`
> **Output:** `4`
> **Explanation:** No edges: every vertex is its own SCC.

## Constraints

- `1 <= V <= 5000`
- `0 <= E <= V · (V - 1)`

## Hints

> [!tip]- Hint 1
> Two vertices are in the same SCC exactly when each can reach the other. Computing reachability from every vertex answers that, but costs O(V · (V + E)).

> [!tip]- Hint 2
> **Kosaraju:** (1) DFS the graph and record vertices by **finish time**. (2) Reverse every edge. (3) DFS the reversed graph in **decreasing finish time**; each DFS tree is one SCC.

## Brute Force

> [!note]- Pseudo Code
> ```
> reach[u] = set of vertices reachable from u (DFS from every u)
> assigned = array of false, count = 0
> for u from 0 to V-1:
>     if not assigned[u]:
>         count += 1
>         for v from 0 to V-1:
>             if v in reach[u] and u in reach[v]: assigned[v] = true
> return count
> ```

> [!info] Complexity
> **Time:** `O(V · (V + E) + V²)` · **Space:** `O(V²)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     void dfs(int u, vector<vector<int>>& adj, vector<char>& seen) {
>         seen[u] = 1;
>         for (int v : adj[u]) if (!seen[v]) dfs(v, adj, seen);
>     }
> public:
>     int kosaraju(int V, vector<vector<int>>& adj) {
>         vector<vector<char>> reach(V, vector<char>(V, 0));
>         for (int u = 0; u < V; u++) dfs(u, adj, reach[u]);  // reachability from every vertex
>         vector<bool> assigned(V, false);
>         int count = 0;
>         for (int u = 0; u < V; u++) {
>             if (assigned[u]) continue;
>             count++;
>             for (int v = 0; v < V; v++)
>                 if (reach[u][v] && reach[v][u]) assigned[v] = true;  // mutually reachable
>         }
>         return count;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> order = []
> for u: if not visited: dfs1(u)            // push u to order after its neighbours finish
> rev = reversed graph
> count = 0
> for u in reverse(order):
>     if not visited2[u]: dfs2(u) on rev, count += 1
> return count
> ```

> [!info] Complexity
> **Time:** `O(V + E)` · **Space:** `O(V + E)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     void dfs1(int u, vector<vector<int>>& adj, vector<bool>& seen, vector<int>& order) {
>         seen[u] = true;
>         for (int v : adj[u]) if (!seen[v]) dfs1(v, adj, seen, order);
>         order.push_back(u);  // record finish time
>     }
>     void dfs2(int u, vector<vector<int>>& rev, vector<bool>& seen) {
>         seen[u] = true;
>         for (int v : rev[u]) if (!seen[v]) dfs2(v, rev, seen);
>     }
> public:
>     int kosaraju(int V, vector<vector<int>>& adj) {
>         vector<bool> seen(V, false);
>         vector<int> order;
>         for (int u = 0; u < V; u++) if (!seen[u]) dfs1(u, adj, seen, order);
>         vector<vector<int>> rev(V);
>         for (int u = 0; u < V; u++) for (int v : adj[u]) rev[v].push_back(u);
>         fill(seen.begin(), seen.end(), false);
>         int count = 0;
>         for (int i = V - 1; i >= 0; i--)  // decreasing finish time
>             if (!seen[order[i]]) { dfs2(order[i], rev, seen); count++; }
>         return count;
>     }
> };
> ```

---
[[211-palindrome-number|← Prev]] · [[00-index|All Problems]] · [[213-maximum-consecutive-ones|Next →]]
