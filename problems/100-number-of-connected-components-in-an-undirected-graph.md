---
number: 100
title: "Number of Connected Components in an Undirected Graph"
difficulty: Core
topics: [Graphs, Disjoint Set Union]
tags: [dsa, graphs, disjoint-set-union]
status: todo
---
# Number of Connected Components in an Undirected Graph

<span class="badge core">Core</span> <span class="badge topic">Graphs</span> <span class="badge topic">Disjoint Set Union</span>

> [!abstract] Problem
> There are `n` nodes labelled `0` to `n - 1` and a list of undirected `edges`, where `edges[i] = [a, b]` connects `a` and `b`. Return the **number of connected components**.

## Examples

> [!example] Example 1
> **Input:** `n = 5`, `edges = [[0, 1], [1, 2], [3, 4]]`
> **Output:** `2`
> **Explanation:** `{0, 1, 2}` and `{3, 4}`.

> [!example] Example 2
> **Input:** `n = 5`, `edges = [[0, 1], [1, 2], [2, 3], [3, 4]]`
> **Output:** `1`
> **Explanation:** One chain through every node.

> [!example] Example 3
> **Input:** `n = 3`, `edges = []`
> **Output:** `3`
> **Explanation:** Every node is on its own.

## Constraints

- `1 <= n <= 2000`
- `0 <= edges.length <= 5000`
- No self-loops or repeated edges.

## Hints

> [!tip]- Hint 1
> Two nodes are in the same component if you can walk from one to the other. You could repeatedly spread the smallest label along edges until nothing changes, but that can take many passes.

> [!tip]- Hint 2
> Use **Union-Find (DSU)**: start with `n` components and merge the endpoints of each edge. Every successful union reduces the count by one.

## Brute Force

> [!note]- Pseudo Code
> ```
> label[i] = i for every node
> repeat until no label changes:
>     for (a, b) in edges:
>         m = min(label[a], label[b])
>         label[a] = label[b] = m
> return number of distinct labels
> ```

> [!info] Complexity
> **Time:** `O(n · E)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int countComponents(int n, vector<vector<int>>& edges) {
>         vector<int> label(n);
>         iota(label.begin(), label.end(), 0);
>         bool changed = true;
>         while (changed) {  // keep pushing the smallest label across edges
>             changed = false;
>             for (auto& e : edges) {
>                 int m = min(label[e[0]], label[e[1]]);
>                 if (label[e[0]] != m || label[e[1]] != m) { label[e[0]] = label[e[1]] = m; changed = true; }
>             }
>         }
>         return set<int>(label.begin(), label.end()).size();
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> parent[i] = i, components = n
> find(x): while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
>          return x
> for (a, b) in edges:
>     ra = find(a), rb = find(b)
>     if ra != rb: union them (smaller rank under larger); components -= 1
> return components
> ```

> [!info] Complexity
> **Time:** `O((n + E) · α(n))` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     vector<int> parent, rnk;
>     int find(int x) {
>         while (parent[x] != x) { parent[x] = parent[parent[x]]; x = parent[x]; }  // path halving
>         return x;
>     }
> public:
>     int countComponents(int n, vector<vector<int>>& edges) {
>         parent.resize(n); rnk.assign(n, 0);
>         iota(parent.begin(), parent.end(), 0);
>         int components = n;
>         for (auto& e : edges) {
>             int a = find(e[0]), b = find(e[1]);
>             if (a == b) continue;
>             if (rnk[a] < rnk[b]) swap(a, b);
>             parent[b] = a;
>             if (rnk[a] == rnk[b]) rnk[a]++;
>             components--;
>         }
>         return components;
>     }
> };
> ```

---
[[099-house-robber|← Prev]] · [[00-index|All Problems]] · [[101-reverse-a-number|Next →]]
