---
number: 173
title: "Construct a BST from a Preorder Traversal"
difficulty: Core
topics: [Binary Search Trees]
tags: [dsa, binary-search-trees]
status: todo
---
# Construct a BST from a Preorder Traversal

<span class="badge core">Core</span> <span class="badge topic">Binary Search Trees</span>

> [!abstract] Problem
> Given an array `preorder` of **distinct** values that is the preorder traversal of a binary search tree, build the BST and return its `root`.

## Examples

> [!example] Example 1
> **Input:** `preorder = [8, 5, 1, 7, 10, 12]`
> **Output:** `[8, 5, 10, 1, 7, null, 12]`
> ![[tree-9015d4ed.svg]]

> [!example] Example 2
> **Input:** `preorder = [1, 3]`
> **Output:** `[1, null, 3]`
> **Explanation:** 3 is larger than 1, so it goes right.

> [!example] Example 3
> **Input:** `preorder = [4]`
> **Output:** `[4]`
> **Explanation:** A single node.

## Constraints

- `1 <= preorder.length <= 100`
- `1 <= preorder[i] <= 10^8`
- All values are distinct.

## Hints

> [!tip]- Hint 1
> The first value is the root. Inserting every later value into the BST one by one works, but each insert walks a path from the root.

> [!tip]- Hint 2
> Build recursively with an **upper bound**: a node can take the next preorder value only if it's smaller than the bound. Each value is consumed exactly once, giving O(n).

## Brute Force

> [!note]- Pseudo Code
> ```
> root = new node(preorder[0])
> for each later value v:
>     insert v into the BST starting from root
> return root
> ```

> [!info] Complexity
> **Time:** `O(n²) worst case (sorted input)` · **Space:** `O(n)`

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
>     TreeNode* insert(TreeNode* node, int v) {
>         if (!node) return new TreeNode(v);
>         if (v < node->val) node->left = insert(node->left, v);
>         else node->right = insert(node->right, v);
>         return node;
>     }
> public:
>     TreeNode* bstFromPreorder(vector<int>& preorder) {
>         TreeNode* root = nullptr;
>         for (int v : preorder) root = insert(root, v);  // one root-to-leaf walk per value
>         return root;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> i = 0
> build(bound):
>     if i == n or preorder[i] > bound: return null
>     node = new node(preorder[i]); i += 1
>     node.left = build(node.val)
>     node.right = build(bound)
>     return node
> return build(+infinity)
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
>     int i = 0;
>     TreeNode* build(vector<int>& pre, int bound) {
>         if (i == (int)pre.size() || pre[i] > bound) return nullptr;
>         TreeNode* node = new TreeNode(pre[i++]);
>         node->left = build(pre, node->val);   // left subtree: values below this node
>         node->right = build(pre, bound);      // right subtree: up to the parent's bound
>         return node;
>     }
> public:
>     TreeNode* bstFromPreorder(vector<int>& preorder) {
>         i = 0;
>         return build(preorder, INT_MAX);
>     }
> };
> ```

---
[[172-kmp-algorithm-or-lps-array|← Prev]] · [[00-index|All Problems]] · [[174-fractional-knapsack|Next →]]
