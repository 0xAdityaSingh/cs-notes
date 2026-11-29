---
number: 323
title: "Correct BST with Two Nodes Swapped"
difficulty: Pro
topics: [Binary Search Trees]
tags: [dsa, binary-search-trees]
status: todo
---
# Correct BST with Two Nodes Swapped

<span class="badge pro">Pro</span> <span class="badge topic">Binary Search Trees</span>

> [!abstract] Problem
> The values of **exactly two nodes** of a binary search tree were swapped by mistake. Recover the tree **in place**, without changing its structure.

## Examples

> [!example] Example 1
> **Input:** `root = [1, 3, null, null, 2]`
> **Output:** `[3, 1, null, null, 2]`
> **Explanation:** 3 can't be in 1's left subtree; swapping 1 and 3 fixes the BST.
> ![[tree-212bbcb2.svg]]

> [!example] Example 2
> **Input:** `root = [3, 1, 4, null, null, 2]`
> **Output:** `[2, 1, 4, null, null, 3]`
> **Explanation:** 2 can't be in 3's right subtree; swap 2 and 3.

> [!example] Example 3
> **Input:** `root = [2, 3, 1]`
> **Output:** `[2, 1, 3]`
> **Explanation:** The two leaves were swapped.

## Constraints

- `2 <= number of nodes <= 1000`
- `-2^31 <= Node.val <= 2^31 - 1`

## Hints

> [!tip]- Hint 1
> An inorder traversal of a valid BST is sorted. Swapping two values creates one or two places where `prev > current`.

> [!tip]- Hint 2
> During inorder, remember the previous node. The **first** violation gives the first wrong node (`prev`); the **last** violation gives the second (`current`). Swap their values at the end.

## Brute Force

> [!note]- Pseudo Code
> ```
> vals = inorder traversal values
> sort vals
> walk the tree inorder again, writing vals back one by one
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(n)`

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
>     void collect(TreeNode* r, vector<int>& v) {
>         if (!r) return;
>         collect(r->left, v); v.push_back(r->val); collect(r->right, v);
>     }
>     void write(TreeNode* r, const vector<int>& v, int& i) {
>         if (!r) return;
>         write(r->left, v, i); r->val = v[i++]; write(r->right, v, i);
>     }
> public:
>     void recoverTree(TreeNode* root) {
>         vector<int> vals;
>         collect(root, vals);
>         sort(vals.begin(), vals.end());  // the correct inorder order
>         int i = 0;
>         write(root, vals, i);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> first = second = prev = null
> inorder(node):
>     if node is null: return
>     inorder(node.left)
>     if prev and prev.val > node.val:
>         if first is null: first = prev
>         second = node
>     prev = node
>     inorder(node.right)
> inorder(root)
> swap(first.val, second.val)
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(h) recursion (Morris traversal makes it O(1))`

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
>     TreeNode *first = nullptr, *second = nullptr, *prev = nullptr;
>     void inorder(TreeNode* node) {
>         if (!node) return;
>         inorder(node->left);
>         if (prev && prev->val > node->val) {  // out-of-order pair
>             if (!first) first = prev;
>             second = node;
>         }
>         prev = node;
>         inorder(node->right);
>     }
> public:
>     void recoverTree(TreeNode* root) {
>         inorder(root);
>         swap(first->val, second->val);
>     }
> };
> ```

---
[[322-sparse-matrix-multiplication|← Prev]] · [[00-index|All Problems]] · [[324-rotate-string|Next →]]
