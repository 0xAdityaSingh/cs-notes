---
number: 143
title: "Bridges in Graph"
difficulty: Pro
topics: [Graphs, DFS]
tags: [dsa, graphs, dfs]
status: todo
---
# Bridges in Graph

<span class="badge pro">Pro</span> <span class="badge topic">Graphs</span> <span class="badge topic">DFS</span>

> [!abstract] Problem
> A network has `n` servers numbered `0` to `n - 1` and undirected `connections`. A connection is **critical** (a **bridge**) if removing it disconnects some servers that were previously connected.
>
> Return all critical connections, in any order.

## Examples

> [!example] Example 1
> **Input:** `n = 4`, `connections = [[0,1], [1,2], [2,0], [1,3]]`
> **Output:** `[[1,3]]`
> **Explanation:** Edges of the triangle 0-1-2 lie on a cycle; only 1-3 is a bridge.

> [!example] Example 2
> **Input:** `n = 2`, `connections = [[0,1]]`
> **Output:** `[[0,1]]`

> [!example] Example 3
> **Input:** `n = 3`, `connections = [[0,1], [1,2], [2,0]]`
> **Output:** `[]`
> **Explanation:** Every edge is on a cycle.

## Constraints

- `2 <= n <= 10^5`
- `n - 1 <= connections.length <= 10^5`
- The graph is connected; no repeated edges.

## Hints

> [!tip]- Hint 1
> An edge is a bridge exactly when it isn't on any cycle. Removing each edge and checking connectivity works, but costs O(E·(V + E)).

> [!tip]- Hint 2
> **Tarjan's algorithm:** in one DFS, record each node's discovery time `tin` and `low` (earliest `tin` reachable using back edges). Edge `u-v` (v a child) is a bridge if `low[v] > tin[u]`.

## Brute Force

> [!note]- Pseudo Code
> ```
> for each edge e:
>     build the graph without e
>     if a BFS from 0 doesn't reach every node: e is a bridge
> ```

> [!info] Complexity
> **Time:** `O(E·(V + E))` · **Space:** `O(V + E)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<vector<int>> criticalConnections(int n, vector<vector<int>>& connections) {
>         vector<vector<int>> result;
>         for (size_t skip = 0; skip < connections.size(); skip++) {
>             vector<vector<int>> g(n);
>             for (size_t e = 0; e < connections.size(); e++) {
>                 if (e == skip) continue;  // remove this edge
>                 g[connections[e][0]].push_back(connections[e][1]);
>                 g[connections[e][1]].push_back(connections[e][0]);
>             }
>             vector<bool> seen(n, false);
>             queue<int> q; q.push(0); seen[0] = true;
>             int reached = 1;
>             while (!q.empty()) {
>                 int u = q.front(); q.pop();
>                 for (int v : g[u]) if (!seen[v]) { seen[v] = true; reached++; q.push(v); }
>             }
>             if (reached < n) result.push_back(connections[skip]);
>         }
>         return result;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> timer = 0
> dfs(u, parent):
>     tin[u] = low[u] = timer++
>     for v in adj[u]:
>         if v == parent: continue
>         if v unvisited:
>             dfs(v, u)
>             low[u] = min(low[u], low[v])
>             if low[v] > tin[u]: add bridge (u, v)
>         else:
>             low[u] = min(low[u], tin[v])     // back edge
> dfs(0, -1)
> ```

> [!info] Complexity
> **Time:** `O(V + E)` · **Space:** `O(V + E)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     vector<vector<int>> g, result;
>     vector<int> tin, low;
>     int timer = 0;
>     void dfs(int u, int parent) {
>         tin[u] = low[u] = timer++;
>         for (int v : g[u]) {
>             if (v == parent) continue;
>             if (tin[v] == -1) {
>                 dfs(v, u);
>                 low[u] = min(low[u], low[v]);
>                 if (low[v] > tin[u]) result.push_back({u, v});  // v's subtree can't reach above u
>             } else {
>                 low[u] = min(low[u], tin[v]);  // back edge
>             }
>         }
>     }
> public:
>     vector<vector<int>> criticalConnections(int n, vector<vector<int>>& connections) {
>         g.assign(n, {}); tin.assign(n, -1); low.assign(n, 0); result.clear(); timer = 0;
>         for (auto& e : connections) { g[e[0]].push_back(e[1]); g[e[1]].push_back(e[0]); }
>         dfs(0, -1);
>         return result;
>     }
> };
> ```

---
[[142-largest-bst-in-binary-tree|← Prev]] · [[00-index|All Problems]] · [[144-implement-stack-using-arrays|Next →]]
