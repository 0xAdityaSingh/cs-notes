---
number: 18
title: "Maximum Depth in BT"
difficulty: Core
topics: [Binary Trees]
tags: [dsa, binary-trees]
status: todo
---
# Maximum Depth in BT

<span class="badge core">Core</span> <span class="badge topic">Binary Trees</span>

> [!abstract] Problem
> Given the `root` of a binary tree, return its **maximum depth**: the number of nodes on the longest path from the root down to a leaf.

## Examples

> [!example] Example 1
> **Input:** `root = [3, 9, 20, null, null, 15, 7]`
> **Output:** `3`
> **Explanation:** Path `3 → 20 → 15`.
> ![[tree-e9e54cc1.svg]]

> [!example] Example 2
> **Input:** `root = [1, null, 2]`
> **Output:** `2`

> [!example] Example 3
> **Input:** `root = []`
> **Output:** `0`
> **Explanation:** Empty tree.

## Constraints

- `0 <= number of nodes <= 10^4`
- `-100 <= Node.val <= 100`

## Hints

> [!tip]- Hint 1
> Depth is just the number of levels. A level-order traversal can count them.

> [!tip]- Hint 2
> Recursively: `depth(node) = 1 + max(depth(left), depth(right))`, with `depth(null) = 0`.

## Brute Force

> [!note]- Pseudo Code
> ```
> if root is null: return 0
> queue = [root], depth = 0
> while queue not empty:
>     depth += 1
>     repeat queue.size times:
>         node = queue.pop_front()
>         push node's non-null children
> return depth
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n) queue`

> [!warning]- C++ Code
> ```cpp
> /*
> struct TreeNode {
>     int val;
>     TreeNode* left;
>     TreeNode* right;
>     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
> };
> */
> class Solution {
> public:
>     int maxDepth(TreeNode* root) {
>         if (!root) return 0;
>         queue<TreeNode*> q;
>         q.push(root);
>         int depth = 0;
>         while (!q.empty()) {
>             depth++;  // one full level per round
>             for (int i = q.size(); i > 0; i--) {
>                 TreeNode* node = q.front(); q.pop();
>                 if (node->left) q.push(node->left);
>                 if (node->right) q.push(node->right);
>             }
>         }
>         return depth;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> depth(node):
>     if node is null: return 0
>     return 1 + max(depth(node.left), depth(node.right))
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(h) recursion`

> [!success]- C++ Code
> ```cpp
> /*
> struct TreeNode {
>     int val;
>     TreeNode* left;
>     TreeNode* right;
>     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
> };
> */
> class Solution {
> public:
>     int maxDepth(TreeNode* root) {
>         if (!root) return 0;
>         return 1 + max(maxDepth(root->left), maxDepth(root->right));
>     }
> };
> ```

---
[[017-grid-unique-paths|← Prev]] · [[00-index|All Problems]] · [[019-rotten-oranges|Next →]]
