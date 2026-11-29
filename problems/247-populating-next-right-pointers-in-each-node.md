---
number: 247
title: "Populating Next Right Pointers in Each Node"
difficulty: Core
topics: [Binary Trees]
tags: [dsa, binary-trees]
status: todo
---
# Populating Next Right Pointers in Each Node

<span class="badge core">Core</span> <span class="badge topic">Binary Trees</span>

> [!abstract] Problem
> You're given a **perfect** binary tree (every internal node has two children and all leaves are on the same level). Each node has an extra pointer `next`.
>
> Set every node's `next` to the node immediately to its **right on the same level**, or `null` if it's the last node of its level. Return the root.

## Examples

> [!example] Example 1
> **Input:** `root = [1, 2, 3, 4, 5, 6, 7]`
> **Output:** `[1, #, 2, 3, #, 4, 5, 6, 7, #]`
> **Explanation:** Each level, read through `next` pointers, ends with `#` (null).
> ![[tree-01ff6e03.svg]]

> [!example] Example 2
> **Input:** `root = [1]`
> **Output:** `[1, #]`
> **Explanation:** A single node has no right neighbour.

> [!example] Example 3
> **Input:** `root = []`
> **Output:** `[]`
> **Explanation:** Empty tree.

## Constraints

- `0 <= number of nodes <= 2^12 − 1`
- `-1000 <= Node.val <= 1000`
- The tree is perfect.

## Hints

> [!tip]- Hint 1
> A level-order traversal (BFS) visits each level left to right, so you can link each node to the one popped after it on the same level.

> [!tip]- Hint 2
> You don't need a queue: once a level is linked, walk it with `next` and connect the level below. `node.left.next = node.right`, and `node.right.next = node.next.left`.

## Brute Force

> [!note]- Pseudo Code
> ```
> if root is null: return root
> queue = [root]
> while queue not empty:
>     size = queue.size
>     for i from 0 to size-1:
>         node = queue.pop_front()
>         node.next = (i < size - 1) ? queue.front : null
>         push node.left, node.right if present
> return root
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n) queue (the widest level)`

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
> struct PNode {
>     int val;
>     PNode *left = nullptr, *right = nullptr, *next = nullptr;
>     PNode(int x) : val(x) {}
> };
>
> class Solution {
> public:
>     PNode* connect(PNode* root) {
>         if (!root) return root;
>         queue<PNode*> q; q.push(root);
>         while (!q.empty()) {
>             int size = q.size();
>             for (int i = 0; i < size; i++) {
>                 PNode* node = q.front(); q.pop();
>                 node->next = (i < size - 1) ? q.front() : nullptr;  // next node on this level
>                 if (node->left) q.push(node->left);
>                 if (node->right) q.push(node->right);
>             }
>         }
>         return root;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> leftmost = root
> while leftmost and leftmost.left:
>     node = leftmost
>     while node:
>         node.left.next = node.right
>         if node.next: node.right.next = node.next.left
>         node = node.next
>     leftmost = leftmost.left
> return root
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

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
> struct PNode {
>     int val;
>     PNode *left = nullptr, *right = nullptr, *next = nullptr;
>     PNode(int x) : val(x) {}
> };
>
> class Solution {
> public:
>     PNode* connect(PNode* root) {
>         for (PNode* leftmost = root; leftmost && leftmost->left; leftmost = leftmost->left) {
>             for (PNode* node = leftmost; node; node = node->next) {   // walk the linked level
>                 node->left->next = node->right;
>                 if (node->next) node->right->next = node->next->left;  // bridge between parents
>             }
>         }
>         return root;
>     }
> };
> ```

---
[[246-swim-in-rising-water|← Prev]] · [[00-index|All Problems]] · [[248-move-zeros-to-end|Next →]]
