---
number: 47
title: "Clone Graph"
difficulty: Core
topics: [Graphs, DFS]
tags: [dsa, graphs, dfs]
status: todo
---
# Clone Graph

<span class="badge core">Core</span> <span class="badge topic">Graphs</span> <span class="badge topic">DFS</span>

> [!abstract] Problem
> Given a reference to a node in a **connected undirected graph**, return a **deep copy** of the graph. Each node has an integer `val` and a list of `neighbors`.

## Examples

> [!example] Example 1
> **Input:** `adjList = [[2,4], [1,3], [2,4], [1,3]]`
> **Output:** `[[2,4], [1,3], [2,4], [1,3]]`
> **Explanation:** A 4-node cycle `1-2-3-4-1`, copied with new node objects.

> [!example] Example 2
> **Input:** `adjList = [[]]`
> **Output:** `[[]]`
> **Explanation:** One node, no neighbours.

> [!example] Example 3
> **Input:** `adjList = []`
> **Output:** `[]`
> **Explanation:** Empty graph: return `null`.

## Constraints

- `0 <= number of nodes <= 100`
- `1 <= Node.val <= 100`, all values unique
- No self-loops or repeated edges.

## Hints

> [!tip]- Hint 1
> You must create exactly one copy per original node, even though cycles let you reach a node many times.

> [!tip]- Hint 2
> Keep a hash map **original → copy**. DFS: if a node is already in the map, return its copy; otherwise create the copy, store it, then clone its neighbours.

## Brute Force

> [!note]- Pseudo Code
> ```
> if node is null: return null
> pass 1: BFS to collect every original node
>         create copy[orig] = new Node(orig.val) for each
> pass 2: for each orig, for each neighbour nb:
>         copy[orig].neighbors.append(copy[nb])
> return copy[node]
> ```

> [!info] Complexity
> **Time:** `O(V + E), two passes` · **Space:** `O(V)`

> [!warning]- C++ Code
> ```cpp
> /*
> class Node {
> public:
>     int val;
>     vector<Node*> neighbors;
>     Node(int v) : val(v) {}
> };
> */
> class Solution {
> public:
>     Node* cloneGraph(Node* node) {
>         if (!node) return nullptr;
>         unordered_map<Node*, Node*> copy;
>         queue<Node*> q;
>         q.push(node);
>         copy[node] = new Node(node->val);
>         while (!q.empty()) {  // pass 1: create every copy
>             Node* cur = q.front(); q.pop();
>             for (Node* nb : cur->neighbors)
>                 if (!copy.count(nb)) {
>                     copy[nb] = new Node(nb->val);
>                     q.push(nb);
>                 }
>         }
>         for (auto& [orig, clone] : copy)  // pass 2: wire up the edges
>             for (Node* nb : orig->neighbors) clone->neighbors.push_back(copy[nb]);
>         return copy[node];
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> copy = empty hash map
> clone(node):
>     if node in copy: return copy[node]
>     c = new Node(node.val)
>     copy[node] = c                     // store before recursing (handles cycles)
>     for nb in node.neighbors: c.neighbors.append(clone(nb))
>     return c
> return node ? clone(node) : null
> ```

> [!info] Complexity
> **Time:** `O(V + E), one pass` · **Space:** `O(V)`

> [!success]- C++ Code
> ```cpp
> /*
> class Node {
> public:
>     int val;
>     vector<Node*> neighbors;
>     Node(int v) : val(v) {}
> };
> */
> class Solution {
>     unordered_map<Node*, Node*> copy;
> public:
>     Node* cloneGraph(Node* node) {
>         if (!node) return nullptr;
>         if (copy.count(node)) return copy[node];
>         Node* c = new Node(node->val);
>         copy[node] = c;  // register first so cycles find it
>         for (Node* nb : node->neighbors) c->neighbors.push_back(cloneGraph(nb));
>         return c;
>     }
> };
> ```

---
[[046-search-in-rotated-sorted-array-i|← Prev]] · [[00-index|All Problems]] · [[048-maximum-product-subarray-in-an-array|Next →]]
