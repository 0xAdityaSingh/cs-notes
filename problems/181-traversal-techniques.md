---
number: 181
title: "Traversal Techniques"
difficulty: Core
topics: [Graphs, BFS, DFS]
tags: [dsa, graphs, bfs, dfs]
status: todo
---
# Traversal Techniques

<span class="badge core">Core</span> <span class="badge topic">Graphs</span> <span class="badge topic">BFS</span> <span class="badge topic">DFS</span>

> [!abstract] Problem
> Given an undirected graph with `V` vertices (`0` to `V − 1`) as an adjacency list `adj`, return two traversal orders starting from vertex `0`:
> - **BFS**: visit level by level.
> - **DFS**: go as deep as possible before backtracking.
>
> Visit neighbours in the order they appear in `adj[u]`. Only vertices reachable from 0 are included.

## Examples

> [!example] Example 1
> **Input:** `V = 5`, `adj = [[1,2,3], [0], [0,4], [0], [2]]`
> **Output:** BFS `[0, 1, 2, 3, 4]`, DFS `[0, 1, 2, 4, 3]`

> [!example] Example 2
> **Input:** `V = 4`, `adj = [[1,3], [0,2], [1,3], [0,2]]`
> **Output:** BFS `[0, 1, 3, 2]`, DFS `[0, 1, 2, 3]`
> **Explanation:** A 4-cycle.

> [!example] Example 3
> **Input:** `V = 3`, `adj = [[], [2], [1]]`
> **Output:** BFS `[0]`, DFS `[0]`
> **Explanation:** Vertices 1 and 2 aren't reachable from 0.

## Constraints

- `1 <= V <= 10^4`
- `0 <= E <= 10^5`

## Hints

> [!tip]- Hint 1
> Both traversals need a `visited` array so every vertex is processed once, even with cycles.

> [!tip]- Hint 2
> BFS uses a **queue**. DFS is naturally recursive; to avoid deep recursion, use an explicit **stack**, pushing neighbours in **reverse** so they're popped in adjacency order, and mark visited when popped.

## Brute Force

> [!note]- Pseudo Code
> ```
> BFS: visited[0] = true; queue = [0]
>      while queue: u = pop front; out.append(u)
>          for v in adj[u]: if not visited[v]: visited[v] = true; push v
> DFS (recursive): dfs(u): visited[u] = true; out.append(u)
>                          for v in adj[u]: if not visited[v]: dfs(v)
> ```

> [!info] Complexity
> **Time:** `O(V + E)` · **Space:** `O(V) + recursion depth up to V`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     void dfs(int u, vector<vector<int>>& adj, vector<bool>& seen, vector<int>& out) {
>         seen[u] = true;
>         out.push_back(u);
>         for (int v : adj[u]) if (!seen[v]) dfs(v, adj, seen, out);  // recursion can reach depth V
>     }
> public:
>     pair<vector<int>, vector<int>> traversals(int V, vector<vector<int>>& adj) {
>         vector<int> bfs, dfsOrder;
>         vector<bool> seen(V, false);
>         queue<int> q; q.push(0); seen[0] = true;
>         while (!q.empty()) {
>             int u = q.front(); q.pop();
>             bfs.push_back(u);
>             for (int v : adj[u]) if (!seen[v]) { seen[v] = true; q.push(v); }
>         }
>         vector<bool> seen2(V, false);
>         dfs(0, adj, seen2, dfsOrder);
>         return {bfs, dfsOrder};
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> BFS as before.
> DFS (iterative): stack = [0]
>     while stack: u = pop
>         if visited[u]: continue
>         visited[u] = true; out.append(u)
>         for v in adj[u] reversed: if not visited[v]: push v
> ```

> [!info] Complexity
> **Time:** `O(V + E)` · **Space:** `O(V + E) explicit stack, no recursion limit`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     pair<vector<int>, vector<int>> traversals(int V, vector<vector<int>>& adj) {
>         vector<int> bfs, dfs;
>         vector<bool> seen(V, false);
>         queue<int> q; q.push(0); seen[0] = true;
>         while (!q.empty()) {
>             int u = q.front(); q.pop();
>             bfs.push_back(u);
>             for (int v : adj[u]) if (!seen[v]) { seen[v] = true; q.push(v); }
>         }
>         vector<bool> done(V, false);
>         stack<int> st; st.push(0);
>         while (!st.empty()) {
>             int u = st.top(); st.pop();
>             if (done[u]) continue;  // a vertex can be pushed more than once
>             done[u] = true;
>             dfs.push_back(u);
>             for (int i = (int)adj[u].size() - 1; i >= 0; i--)  // reverse so the first neighbour pops first
>                 if (!done[adj[u][i]]) st.push(adj[u][i]);
>         }
>         return {bfs, dfs};
>     }
> };
> ```

---
[[180-top-view-of-bt|← Prev]] · [[00-index|All Problems]] · [[182-pre-post-inorder-in-one-traversal|Next →]]
