---
number: 55
title: "LCA in BST"
difficulty: Core
topics: [Binary Search Trees]
tags: [dsa, binary-search-trees]
status: todo
---
# LCA in BST

<span class="badge core">Core</span> <span class="badge topic">Binary Search Trees</span>

> [!abstract] Problem
> Given a **binary search tree** and two nodes `p` and `q` in it, return their **lowest common ancestor (LCA)**: the deepest node that has both `p` and `q` as descendants. A node counts as a descendant of itself.

## Examples

> [!example] Example 1
> **Input:** `root = [6, 2, 8, 0, 4, 7, 9, null, null, 3, 5]`, `p = 2`, `q = 8`
> **Output:** `6`
> **Explanation:** 2 is in the left subtree of 6 and 8 in the right, so they split at 6.
> ![[tree-dee0266a.svg]]

> [!example] Example 2
> **Input:** same tree, `p = 2`, `q = 4`
> **Output:** `2`
> **Explanation:** 4 is a descendant of 2, and a node is its own descendant.

> [!example] Example 3
> **Input:** `root = [2, 1]`, `p = 2`, `q = 1`
> **Output:** `2`

## Constraints

- `2 <= number of nodes <= 10^5`
- All values are unique.
- `p != q`, and both exist in the tree.

## Hints

> [!tip]- Hint 1
> The general binary-tree LCA works here: recurse into both subtrees and return the node where `p` and `q` are found on different sides. But it ignores the BST ordering.

> [!tip]- Hint 2
> In a BST, if both values are smaller than the current node, the LCA is to the **left**; if both are larger, it's to the **right**; otherwise the current node is the split point.

## Brute Force

> [!note]- Pseudo Code
> ```
> lca(node):                       // ignores BST ordering
>     if node is null or node == p or node == q: return node
>     left = lca(node.left), right = lca(node.right)
>     if left and right: return node
>     return left ? left : right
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
>     TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {
>         if (!root || root == p || root == q) return root;
>         TreeNode* left = lowestCommonAncestor(root->left, p, q);   // searches both sides
>         TreeNode* right = lowestCommonAncestor(root->right, p, q);
>         if (left && right) return root;
>         return left ? left : right;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> node = root
> loop:
>     if p.val < node.val and q.val < node.val: node = node.left
>     else if p.val > node.val and q.val > node.val: node = node.right
>     else: return node              // p and q split here (or one of them is node)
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
>     TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {
>         TreeNode* node = root;
>         while (node) {
>             if (p->val < node->val && q->val < node->val) node = node->left;
>             else if (p->val > node->val && q->val > node->val) node = node->right;
>             else return node;  // values split here
>         }
>         return nullptr;
>     }
> };
> ```

---
[[054-task-scheduler|← Prev]] · [[00-index|All Problems]] · [[056-right-left-view-of-bt|Next →]]
