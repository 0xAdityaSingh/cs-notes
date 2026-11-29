---
number: 262
title: "Number of Provinces"
difficulty: Core
topics: [Graphs, DFS, Union Find]
tags: [dsa, graphs, dfs, union-find]
status: todo
---
# Number of Provinces

<span class="badge core">Core</span> <span class="badge topic">Graphs</span> <span class="badge topic">DFS</span> <span class="badge topic">Union Find</span>

> [!abstract] Problem
> There are `n` cities. `isConnected[i][j] = 1` means cities `i` and `j` are directly connected. A **province** is a group of cities connected directly or indirectly, with no connection to cities outside the group.
>
> Given the `n x n` matrix `isConnected`, return the **number of provinces**.

## Examples

> [!example] Example 1
> **Input:** `isConnected = [[1,1,0],[1,1,0],[0,0,1]]`
> **Output:** `2`
> **Explanation:** Cities 0 and 1 form one province; city 2 is alone.

> [!example] Example 2
> **Input:** `isConnected = [[1,0,0],[0,1,0],[0,0,1]]`
> **Output:** `3`
> **Explanation:** No two cities are connected.

> [!example] Example 3
> **Input:** `isConnected = [[1]]`
> **Output:** `1`
> **Explanation:** A single city is its own province.

## Constraints

- `1 <= n <= 200`
- `isConnected[i][i] == 1`
- `isConnected[i][j] == isConnected[j][i]`, each value `0` or `1`

## Hints

> [!tip]- Hint 1
> Treat cities as nodes and the matrix as an adjacency matrix. A province is a **connected component**.

> [!tip]- Hint 2
> Run DFS/BFS from every unvisited city and count how many times you start one, or merge connected pairs with **Union-Find** and count the roots.

## Brute Force

> [!note]- Pseudo Code
> ```
> reach = copy of isConnected
> for m from 0 to n-1:                // Floyd-Warshall transitive closure
>     for i from 0 to n-1:
>         for j from 0 to n-1:
>             if reach[i][m] and reach[m][j]: reach[i][j] = 1
> count = 0
> for i from 0 to n-1:
>     if no j < i has reach[i][j] == 1: count += 1   // i is the lowest city in its group
> return count
> ```

> [!info] Complexity
> **Time:** `O(n³)` · **Space:** `O(n²)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int findCircleNum(vector<vector<int>>& isConnected) {
>         int n = isConnected.size();
>         vector<vector<int>> reach = isConnected;
>         for (int m = 0; m < n; m++)
>             for (int i = 0; i < n; i++)
>                 for (int j = 0; j < n; j++)
>                     if (reach[i][m] && reach[m][j]) reach[i][j] = 1;
>         int count = 0;
>         for (int i = 0; i < n; i++) {
>             bool leader = true;  // lowest-numbered city of its province
>             for (int j = 0; j < i; j++) if (reach[i][j]) { leader = false; break; }
>             count += leader;
>         }
>         return count;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> visited = array of n false, provinces = 0
> for i from 0 to n-1:
>     if not visited[i]:
>         provinces += 1
>         dfs(i)
>
> dfs(u):
>     visited[u] = true
>     for v from 0 to n-1:
>         if isConnected[u][v] == 1 and not visited[v]: dfs(v)
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     void dfs(int u, vector<vector<int>>& g, vector<bool>& seen) {
>         seen[u] = true;
>         for (int v = 0; v < (int)g.size(); v++)
>             if (g[u][v] && !seen[v]) dfs(v, g, seen);
>     }
> public:
>     int findCircleNum(vector<vector<int>>& isConnected) {
>         int n = isConnected.size(), provinces = 0;
>         vector<bool> seen(n, false);
>         for (int i = 0; i < n; i++)
>             if (!seen[i]) { provinces++; dfs(i, isConnected, seen); }  // new component
>         return provinces;
>     }
> };
> ```

---
[[261-max-consecutive-ones-iii|← Prev]] · [[00-index|All Problems]] · [[263-count-total-nodes-in-a-complete-bt|Next →]]
