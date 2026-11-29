---
number: 142
title: "Largest BST in Binary Tree"
difficulty: Pro
topics: [Binary Search Trees, Binary Trees]
tags: [dsa, binary-search-trees, binary-trees]
status: todo
---
# Largest BST in Binary Tree

<span class="badge pro">Pro</span> <span class="badge topic">Binary Search Trees</span> <span class="badge topic">Binary Trees</span>

> [!abstract] Problem
> Given the `root` of a binary tree, return the **number of nodes** in the largest subtree that is a valid **binary search tree**.
> - A subtree means a node together with **all** of its descendants.
> - A BST here has strictly smaller values in the left subtree and strictly larger values in the right subtree, at every node.

## Examples

> [!example] Example 1
> **Input:** `root = [5, 2, 4, 1, 3]`
> **Output:** `3`
> **Explanation:** The subtree rooted at 2 (`2, 1, 3`) is a BST. The whole tree isn't, because 4 is in 5's right subtree.
> ![[tree-db7ca3f0.svg]]

> [!example] Example 2
> **Input:** `root = [10, 5, 15, 1, 8, null, 7]`
> **Output:** `3`
> **Explanation:** The subtree `5, 1, 8` is a BST; 15's right child 7 breaks the right side.
> ![[tree-762eb6a8.svg]]

> [!example] Example 3
> **Input:** `root = [7]`
> **Output:** `1`
> **Explanation:** A single node is a BST.

## Constraints

- `1 <= number of nodes <= 10^5`
- `-10^4 <= Node.val <= 10^4`

## Hints

> [!tip]- Hint 1
> You can check whether each node's subtree is a BST and count it, but that re-walks the same nodes many times.

> [!tip]- Hint 2
> Go **bottom-up**: each subtree reports (is BST, min, max, size). A node forms a BST when both children do and `left.max < node.val < right.min`.

## Brute Force

> [!note]- Pseudo Code
> ```
> isBST(node, lo, hi): null → true; check lo < val < hi and recurse
> count(node): null → 0; else 1 + count(left) + count(right)
> largest(node):
>     if node is null: return 0
>     if isBST(node, -inf, +inf): return count(node)
>     return max(largest(node.left), largest(node.right))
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
>     bool isBST(TreeNode* node, long long lo, long long hi) {
>         if (!node) return true;
>         if (node->val <= lo || node->val >= hi) return false;
>         return isBST(node->left, lo, node->val) && isBST(node->right, node->val, hi);
>     }
>     int count(TreeNode* node) { return node ? 1 + count(node->left) + count(node->right) : 0; }
> public:
>     int largestBST(TreeNode* root) {
>         if (!root) return 0;
>         if (isBST(root, LLONG_MIN, LLONG_MAX)) return count(root);  // re-checks every subtree from scratch
>         return max(largestBST(root->left), largestBST(root->right));
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> info(node) returns (minVal, maxVal, size), size = -1 if not a BST
>     null → (+inf, -inf, 0)
>     L = info(left), R = info(right)
>     if L.size >= 0 and R.size >= 0 and L.max < val < R.min:
>         size = L.size + R.size + 1, best = max(best, size)
>         return (min(L.min, val), max(R.max, val), size)
>     return (-inf, +inf, -1)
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
>     // returns {min, max, size}; size = -1 means "not a BST"
>     array<long long, 3> info(TreeNode* node) {
>         if (!node) return {LLONG_MAX, LLONG_MIN, 0};
>         auto L = info(node->left), R = info(node->right);
>         if (L[2] >= 0 && R[2] >= 0 && L[1] < node->val && node->val < R[0]) {
>             long long size = L[2] + R[2] + 1;
>             best = max(best, (int)size);
>             return {min<long long>(L[0], node->val), max<long long>(R[1], node->val), size};
>         }
>         return {LLONG_MIN, LLONG_MAX, -1};
>     }
> public:
>     int largestBST(TreeNode* root) {
>         best = 0;
>         info(root);
>         return best;
>     }
> };
> ```

---
[[141-rabin-karp-algorithm|← Prev]] · [[00-index|All Problems]] · [[143-bridges-in-graph|Next →]]
