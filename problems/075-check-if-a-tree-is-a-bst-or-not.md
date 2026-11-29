---
number: 75
title: "Check if a Tree is a BST"
difficulty: Core
topics: [Binary Search Trees]
tags: [dsa, binary-search-trees]
status: todo
---
# Check if a Tree is a BST

<span class="badge core">Core</span> <span class="badge topic">Binary Search Trees</span>

> [!abstract] Problem
> Given the `root` of a binary tree, return `true` if it's a **valid binary search tree**:
> - every value in a node's left subtree is **strictly less** than the node's value,
> - every value in its right subtree is **strictly greater**,
> - and both subtrees are BSTs themselves.

## Examples

> [!example] Example 1
> **Input:** `root = [2, 1, 3]`
> **Output:** `true`
> ![[tree-ee27c8ce.svg]]

> [!example] Example 2
> **Input:** `root = [5, 1, 4, null, null, 3, 6]`
> **Output:** `false`
> **Explanation:** The right child 4 is smaller than the root 5.
> ![[tree-959ecf7d.svg]]

> [!example] Example 3
> **Input:** `root = [5, 4, 6, null, null, 3, 7]`
> **Output:** `false`
> **Explanation:** 3 sits in 5's right subtree but is smaller than 5. Checking only parent-child pairs misses this.
> ![[tree-5ff1a8ec.svg]]

## Constraints

- `1 <= number of nodes <= 10^4`
- `-2^31 <= Node.val <= 2^31 - 1`

## Hints

> [!tip]- Hint 1
> Comparing each node only with its direct children isn't enough: a node deep in the right subtree can still be smaller than an ancestor.

> [!tip]- Hint 2
> Pass down an allowed **range** `(low, high)`. Going left tightens `high` to the node's value, going right tightens `low`. Use `long long` bounds so `INT_MIN`/`INT_MAX` values work.

## Brute Force

> [!note]- Pseudo Code
> ```
> valid(node):
>     if node is null: return true
>     if node.left and max(node.left subtree) >= node.val: return false
>     if node.right and min(node.right subtree) <= node.val: return false
>     return valid(node.left) and valid(node.right)
> ```

> [!info] Complexity
> **Time:** `O(n²) worst case` · **Space:** `O(h) recursion`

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
>     int maxOf(TreeNode* n) { return n ? max({n->val, maxOf(n->left), maxOf(n->right)}) : INT_MIN; }
>     int minOf(TreeNode* n) { return n ? min({n->val, minOf(n->left), minOf(n->right)}) : INT_MAX; }
> public:
>     bool isValidBST(TreeNode* root) {
>         if (!root) return true;
>         if (root->left && maxOf(root->left) >= root->val) return false;    // rescans whole subtree
>         if (root->right && minOf(root->right) <= root->val) return false;
>         return isValidBST(root->left) && isValidBST(root->right);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> check(node, low, high):
>     if node is null: return true
>     if not (low < node.val < high): return false
>     return check(node.left, low, node.val) and check(node.right, node.val, high)
> return check(root, -infinity, +infinity)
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
>     bool check(TreeNode* node, long long low, long long high) {
>         if (!node) return true;
>         if (node->val <= low || node->val >= high) return false;
>         return check(node->left, low, node->val) && check(node->right, node->val, high);
>     }
> public:
>     bool isValidBST(TreeNode* root) { return check(root, LLONG_MIN, LLONG_MAX); }
> };
> ```

---
[[074-meeting-rooms-ii|← Prev]] · [[00-index|All Problems]] · [[076-n-queen|Next →]]
