---
number: 315
title: "Closest Binary Search Tree Value"
difficulty: Core
topics: [Binary Search Trees]
tags: [dsa, binary-search-trees]
status: todo
---
# Closest Binary Search Tree Value

<span class="badge core">Core</span> <span class="badge topic">Binary Search Trees</span>

> [!abstract] Problem
> Given the `root` of a binary search tree and a real number `target`, return the node value **closest** to `target`. If two values are equally close, return the **smaller** one.

## Examples

> [!example] Example 1
> **Input:** `root = [4, 2, 5, 1, 3]`, `target = 3.714286`
> **Output:** `4`
> **Explanation:** |4 − 3.71| = 0.29 beats |3 − 3.71| = 0.71.
> ![[tree-3a119bee.svg]]

> [!example] Example 2
> **Input:** `root = [1]`, `target = 4.428571`
> **Output:** `1`
> **Explanation:** The only value.

> [!example] Example 3
> **Input:** `root = [4, 2, 5, 1, 3]`, `target = 3.5`
> **Output:** `3`
> **Explanation:** 3 and 4 tie at 0.5; return the smaller.

## Constraints

- `1 <= number of nodes <= 10^4`
- `0 <= Node.val <= 10^9`
- `-10^9 <= target <= 10^9`

## Hints

> [!tip]- Hint 1
> A full traversal checks every node in O(n). The BST ordering tells you which subtree can hold something closer.

> [!tip]- Hint 2
> Walk down from the root, updating the best value as you go: go left if `target < node.val`, otherwise right. The closest value must lie on that path.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = root.val
> visit every node (any traversal):
>     if |v - target| < |best - target|, or equal and v < best: best = v
> return best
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
>     void visit(TreeNode* node, double target, int& best) {
>         if (!node) return;
>         double d = fabs(node->val - target), bd = fabs(best - target);
>         if (d < bd || (d == bd && node->val < best)) best = node->val;
>         visit(node->left, target, best);   // ignores the BST order
>         visit(node->right, target, best);
>     }
> public:
>     int closestValue(TreeNode* root, double target) {
>         int best = root->val;
>         visit(root, target, best);
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> best = root.val, node = root
> while node:
>     if |node.val - target| < |best - target|, or equal and node.val < best: best = node.val
>     node = target < node.val ? node.left : node.right
> return best
> ```

> [!info] Complexity
> **Time:** `O(h)` · **Space:** `O(1)`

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
>     int closestValue(TreeNode* root, double target) {
>         int best = root->val;
>         for (TreeNode* node = root; node; node = target < node->val ? node->left : node->right) {
>             double d = fabs(node->val - target), bd = fabs(best - target);
>             if (d < bd || (d == bd && node->val < best)) best = node->val;  // ties go to the smaller value
>         }
>         return best;
>     }
> };
> ```

---
[[314-divide-two-numbers-without-multiplication-and-division|← Prev]] · [[00-index|All Problems]] · [[316-tree-diameter|Next →]]
