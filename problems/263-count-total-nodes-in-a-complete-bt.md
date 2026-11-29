---
number: 263
title: "Count Total Nodes in a Complete Binary Tree"
difficulty: Core
topics: [Binary Trees, Binary Search]
tags: [dsa, binary-trees, binary-search]
status: todo
---
# Count Total Nodes in a Complete Binary Tree

<span class="badge core">Core</span> <span class="badge topic">Binary Trees</span> <span class="badge topic">Binary Search</span>

> [!abstract] Problem
> Given the `root` of a **complete** binary tree, return the number of nodes.
> - In a complete binary tree every level is full except possibly the last, and the last level's nodes are as far left as possible.
> - Aim for better than O(n).

## Examples

> [!example] Example 1
> **Input:** `root = [1, 2, 3, 4, 5, 6]`
> **Output:** `6`
> ![[tree-dddf668a.svg]]

> [!example] Example 2
> **Input:** `root = []`
> **Output:** `0`
> **Explanation:** Empty tree.

> [!example] Example 3
> **Input:** `root = [1]`
> **Output:** `1`

## Constraints

- `0 <= number of nodes <= 5 * 10^4`
- The tree is complete.

## Hints

> [!tip]- Hint 1
> If the leftmost depth equals the rightmost depth from a node, its subtree is a **perfect** tree with `2^h - 1` nodes. No need to visit them.

> [!tip]- Hint 2
> Otherwise recurse into both children. Only one side can be imperfect at each level, so you do O(log n) recursive calls, each computing depths in O(log n).

## Brute Force

> [!note]- Pseudo Code
> ```
> count(node):
>     if node is null: return 0
>     return 1 + count(node.left) + count(node.right)
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(h) recursion`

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
>     int countNodes(TreeNode* root) {
>         if (!root) return 0;
>         return 1 + countNodes(root->left) + countNodes(root->right);  // visits every node
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> count(node):
>     if node is null: return 0
>     lh = height going only left from node
>     rh = height going only right from node
>     if lh == rh: return 2^lh - 1              // perfect subtree
>     return 1 + count(node.left) + count(node.right)
> ```

> [!info] Complexity
> **Time:** `O(log² n)` · **Space:** `O(log n) recursion`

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
>     int countNodes(TreeNode* root) {
>         if (!root) return 0;
>         int lh = 0, rh = 0;
>         for (TreeNode* p = root; p; p = p->left) lh++;
>         for (TreeNode* p = root; p; p = p->right) rh++;
>         if (lh == rh) return (1 << lh) - 1;  // perfect: count without visiting
>         return 1 + countNodes(root->left) + countNodes(root->right);
>     }
> };
> ```

---
[[262-number-of-provinces|← Prev]] · [[00-index|All Problems]] · [[264-best-time-to-buy-and-sell-stock-with-transaction-fees|Next →]]
