---
number: 88
title: "Lowest Common Ancestor in BT"
difficulty: Pro
topics: [Binary Trees]
tags: [dsa, binary-trees]
status: todo
---
# Lowest Common Ancestor in BT

<span class="badge pro">Pro</span> <span class="badge topic">Binary Trees</span>

> [!abstract] Problem
> Given the `root` of a binary tree and two nodes `p` and `q` in it, return their **lowest common ancestor (LCA)**: the deepest node that has both `p` and `q` as descendants. A node counts as a descendant of itself.

## Examples

> [!example] Example 1
> **Input:** `root = [3, 5, 1, 6, 2, 0, 8, null, null, 7, 4]`, `p = 5`, `q = 1`
> **Output:** `3`
> **Explanation:** 5 and 1 are in different subtrees of 3.
> ![[tree-b3623f45.svg]]

> [!example] Example 2
> **Input:** same tree, `p = 5`, `q = 4`
> **Output:** `5`
> **Explanation:** 4 is below 5, and a node is its own descendant.

> [!example] Example 3
> **Input:** `root = [1, 2]`, `p = 1`, `q = 2`
> **Output:** `1`
> **Explanation:** The root is an ancestor of every node.

## Constraints

- `2 <= number of nodes <= 10^5`
- All values are unique.
- `p != q`, and both exist in the tree.

## Hints

> [!tip]- Hint 1
> Record the path from the root to `p` and from the root to `q`. The LCA is the last node the two paths have in common.

> [!tip]- Hint 2
> One recursion is enough: return the node itself if it's `p`, `q` or null. If both the left and right calls return non-null, the current node is the LCA; otherwise pass up whichever side is non-null.

## Brute Force

> [!note]- Pseudo Code
> ```
> path(node, target, out):  // root-to-target path
>     if node is null: return false
>     out.push(node)
>     if node == target or path(left) or path(right): return true
>     out.pop(); return false
> pp = path to p, pq = path to q
> return the last index where pp[i] == pq[i]
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n) for the two paths`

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
>     bool path(TreeNode* node, TreeNode* target, vector<TreeNode*>& out) {
>         if (!node) return false;
>         out.push_back(node);
>         if (node == target || path(node->left, target, out) || path(node->right, target, out)) return true;
>         out.pop_back();  // target not under this node
>         return false;
>     }
> public:
>     TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {
>         vector<TreeNode*> pp, pq;
>         path(root, p, pp);
>         path(root, q, pq);
>         TreeNode* lca = nullptr;
>         for (size_t i = 0; i < pp.size() && i < pq.size() && pp[i] == pq[i]; i++) lca = pp[i];
>         return lca;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> lca(node):
>     if node is null or node == p or node == q: return node
>     l = lca(node.left), r = lca(node.right)
>     if l and r: return node      // p and q on different sides
>     return l ? l : r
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
>     TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {
>         if (!root || root == p || root == q) return root;
>         TreeNode* l = lowestCommonAncestor(root->left, p, q);
>         TreeNode* r = lowestCommonAncestor(root->right, p, q);
>         if (l && r) return root;  // split point
>         return l ? l : r;
>     }
> };
> ```

---
[[087-roman-to-integer|← Prev]] · [[00-index|All Problems]] · [[089-non-overlapping-intervals|Next →]]
