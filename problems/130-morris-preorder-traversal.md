---
number: 130
title: "Morris Preorder Traversal"
difficulty: Pro
topics: [Binary Trees]
tags: [dsa, binary-trees]
status: todo
---
# Morris Preorder Traversal

<span class="badge pro">Pro</span> <span class="badge topic">Binary Trees</span>

> [!abstract] Problem
> Given the `root` of a binary tree, return its **preorder traversal** (node, left, right) using **O(1) extra space**: no recursion and no explicit stack.

## Examples

> [!example] Example 1
> **Input:** `root = [1, 2, 3, 4, 5, null, 6]`
> **Output:** `[1, 2, 4, 5, 3, 6]`
> ![[tree-f3692e44.svg]]

> [!example] Example 2
> **Input:** `root = [1, null, 2, 3]`
> **Output:** `[1, 2, 3]`
> **Explanation:** 2 is the right child of 1, and 3 is the left child of 2.

> [!example] Example 3
> **Input:** `root = []`
> **Output:** `[]`
> **Explanation:** An empty tree has no nodes.

## Constraints

- `0 <= number of nodes <= 10^5`
- `-100 <= Node.val <= 100`

## Hints

> [!tip]- Hint 1
> Recursion or an explicit stack is the easy way, but costs O(h) space. To return to a node after its left subtree without a stack, you need a pointer back to it.

> [!tip]- Hint 2
> Before going left, find the **inorder predecessor** (rightmost node of the left subtree) and point its `right` at the current node. For preorder, **visit the node when you create that thread**; remove the thread when you come back.

## Brute Force

> [!note]- Pseudo Code
> ```
> preorder(node):
>     if node is null: return
>     result.append(node.val)
>     preorder(node.left)
>     preorder(node.right)
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(h) recursion stack`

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
>     void go(TreeNode* node, vector<int>& res) {
>         if (!node) return;
>         res.push_back(node->val);
>         go(node->left, res);
>         go(node->right, res);
>     }
> public:
>     vector<int> preorder(TreeNode* root) {
>         vector<int> res;
>         go(root, res);
>         return res;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> cur = root
> while cur:
>     if cur.left is null:
>         visit cur; cur = cur.right
>     else:
>         pred = rightmost node of cur.left (stop if pred.right == cur)
>         if pred.right is null:
>             visit cur                  // first arrival
>             pred.right = cur; cur = cur.left
>         else:
>             pred.right = null          // second arrival: undo the thread
>             cur = cur.right
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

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
>     vector<int> preorder(TreeNode* root) {
>         vector<int> res;
>         TreeNode* cur = root;
>         while (cur) {
>             if (!cur->left) { res.push_back(cur->val); cur = cur->right; continue; }
>             TreeNode* pred = cur->left;
>             while (pred->right && pred->right != cur) pred = pred->right;
>             if (!pred->right) {
>                 res.push_back(cur->val);  // preorder: visit before the left subtree
>                 pred->right = cur;
>                 cur = cur->left;
>             } else {
>                 pred->right = nullptr;    // restore the tree
>                 cur = cur->right;
>             }
>         }
>         return res;
>     }
> };
> ```

---
[[129-find-peak-element|← Prev]] · [[00-index|All Problems]] · [[131-count-inversions|Next →]]
