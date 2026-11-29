---
number: 251
title: "Inorder Successor in BST"
difficulty: Core
topics: [Binary Search Trees]
tags: [dsa, binary-search-trees]
status: todo
---
# Inorder Successor in BST

<span class="badge core">Core</span> <span class="badge topic">Binary Search Trees</span>

> [!abstract] Problem
> Given the `root` of a binary search tree and a node `p` in it, return the **in-order successor** of `p`: the node with the **smallest value greater than** `p.val`. Return `null` if there isn't one. All values are unique.

## Examples

> [!example] Example 1
> **Input:** `root = [2, 1, 3]`, `p = 1`
> **Output:** `2`
> ![[tree-ee27c8ce.svg]]

> [!example] Example 2
> **Input:** `root = [5, 3, 6, 2, 4, null, null, 1]`, `p = 6`
> **Output:** `null`
> **Explanation:** 6 is the largest value.
> ![[tree-f351ba75.svg]]

> [!example] Example 3
> **Input:** `root = [5, 3, 6, 2, 4, null, null, 1]`, `p = 4`
> **Output:** `5`
> **Explanation:** The successor is an ancestor, not in 4's subtree.

## Constraints

- `1 <= number of nodes <= 10^4`
- `-10^5 <= Node.val <= 10^5`
- All values are unique and `p` is in the tree.

## Hints

> [!tip]- Hint 1
> An in-order traversal visits values in sorted order; the node visited right after `p` is the answer.

> [!tip]- Hint 2
> Use the BST property from the root: if `node.val > p.val`, it's a candidate, so remember it and go **left** for something smaller; otherwise go **right**.

## Brute Force

> [!note]- Pseudo Code
> ```
> order = inorder traversal of the tree (sorted nodes)
> for i from 0 to order.length-2:
>     if order[i] == p: return order[i + 1]
> return null
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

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
>     void inorder(TreeNode* n, vector<TreeNode*>& out) {
>         if (!n) return;
>         inorder(n->left, out); out.push_back(n); inorder(n->right, out);
>     }
> public:
>     TreeNode* inorderSuccessor(TreeNode* root, TreeNode* p) {
>         vector<TreeNode*> order;
>         inorder(root, order);                    // whole tree, sorted
>         for (size_t i = 0; i + 1 < order.size(); i++)
>             if (order[i] == p) return order[i + 1];
>         return nullptr;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> succ = null, node = root
> while node:
>     if node.val > p.val:
>         succ = node          // candidate; look for a smaller one
>         node = node.left
>     else:
>         node = node.right
> return succ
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
>     TreeNode* inorderSuccessor(TreeNode* root, TreeNode* p) {
>         TreeNode* succ = nullptr;
>         while (root) {
>             if (root->val > p->val) { succ = root; root = root->left; }  // closest larger so far
>             else root = root->right;
>         }
>         return succ;
>     }
> };
> ```

---
[[250-design-twitter|← Prev]] · [[00-index|All Problems]] · [[252-isomorphic-strings|Next →]]
