---
number: 29
title: "Diameter of Binary Tree"
difficulty: Core
topics: [Binary Trees]
tags: [dsa, binary-trees]
status: todo
---
# Diameter of Binary Tree

<span class="badge core">Core</span> <span class="badge topic">Binary Trees</span>

> [!abstract] Problem
> Given the `root` of a binary tree, return the length of its **diameter**: the number of **edges** on the longest path between any two nodes. The path may or may not pass through the root.

## Examples

> [!example] Example 1
> **Input:** `root = [1, 2, 3, 4, 5]`
> **Output:** `3`
> **Explanation:** Path `4 → 2 → 1 → 3` (or `5 → 2 → 1 → 3`).
> ![[tree-6e00a9d0.svg]]

> [!example] Example 2
> **Input:** `root = [1, 2]`
> **Output:** `1`

> [!example] Example 3
> **Input:** `root = [1]`
> **Output:** `0`
> **Explanation:** A single node has no edges.

## Constraints

- `1 <= number of nodes <= 10^4`
- `-100 <= Node.val <= 100`

## Hints

> [!tip]- Hint 1
> The longest path through a node, turning there, has length `height(left) + height(right)`.

> [!tip]- Hint 2
> Computing heights separately for every node repeats work. Compute height **once** in a post-order DFS and update the diameter on the way back up.

## Brute Force

> [!note]- Pseudo Code
> ```
> height(node): null -> 0, else 1 + max(height(left), height(right))
> best = 0
> for every node:
>     best = max(best, height(node.left) + height(node.right))
> return best
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(h) recursion`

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
>     int height(TreeNode* node) {
>         return node ? 1 + max(height(node->left), height(node->right)) : 0;
>     }
> public:
>     int diameterOfBinaryTree(TreeNode* root) {
>         if (!root) return 0;
>         int through = height(root->left) + height(root->right);  // recomputed per node
>         return max({through, diameterOfBinaryTree(root->left), diameterOfBinaryTree(root->right)});
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> best = 0
> height(node):
>     if node is null: return 0
>     l = height(node.left), r = height(node.right)
>     best = max(best, l + r)
>     return 1 + max(l, r)
> height(root)
> return best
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
>     int best = 0;
>     int height(TreeNode* node) {
>         if (!node) return 0;
>         int l = height(node->left), r = height(node->right);
>         best = max(best, l + r);  // longest path turning at node
>         return 1 + max(l, r);
>     }
> public:
>     int diameterOfBinaryTree(TreeNode* root) {
>         height(root);
>         return best;
>     }
> };
> ```

---
[[028-course-schedule-i|← Prev]] · [[00-index|All Problems]] · [[030-longest-palindromic-substring|Next →]]
