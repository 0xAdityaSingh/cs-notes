---
number: 42
title: "Preorder Traversal"
difficulty: Basic
topics: [Binary Trees]
tags: [dsa, binary-trees]
status: todo
---
# Preorder Traversal

<span class="badge basic">Basic</span> <span class="badge topic">Binary Trees</span>

> [!abstract] Problem
> Given the `root` of a binary tree, return the **preorder traversal** of its values: the node, then its left subtree, then its right subtree.

## Examples

> [!example] Example 1
> **Input:** `root = [1, null, 2, 3]`
> **Output:** `[1, 2, 3]`
> ![[tree-c2f21579.svg]]

> [!example] Example 2
> **Input:** `root = [1, 2, 3, 4, 5]`
> **Output:** `[1, 2, 4, 5, 3]`

> [!example] Example 3
> **Input:** `root = []`
> **Output:** `[]`

## Constraints

- `0 <= number of nodes <= 100`
- `-100 <= Node.val <= 100`

## Hints

> [!tip]- Hint 1
> Recursion is three lines. Iteratively, use a stack and push the **right** child before the left so the left is processed first.

> [!tip]- Hint 2
> **Morris traversal** removes the stack: thread the rightmost node of the left subtree back to the current node, and visit the node when you create the thread.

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
>     void preorder(TreeNode* node, vector<int>& result) {
>         if (!node) return;
>         result.push_back(node->val);
>         preorder(node->left, result);
>         preorder(node->right, result);
>     }
> public:
>     vector<int> preorderTraversal(TreeNode* root) {
>         vector<int> result;
>         preorder(root, result);
>         return result;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> cur = root
> while cur != null:
>     if cur.left is null:
>         visit cur, cur = cur.right
>     else:
>         pred = rightmost node in cur.left (stop if pred.right == cur)
>         if pred.right is null:
>             visit cur                  // preorder: visit before going left
>             pred.right = cur, cur = cur.left
>         else:
>             pred.right = null, cur = cur.right
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1) (Morris traversal)`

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
>     vector<int> preorderTraversal(TreeNode* root) {
>         vector<int> result;
>         TreeNode* cur = root;
>         while (cur) {
>             if (!cur->left) {
>                 result.push_back(cur->val);
>                 cur = cur->right;
>                 continue;
>             }
>             TreeNode* pred = cur->left;
>             while (pred->right && pred->right != cur) pred = pred->right;
>             if (!pred->right) {
>                 result.push_back(cur->val);  // first arrival: visit now
>                 pred->right = cur;
>                 cur = cur->left;
>             } else {
>                 pred->right = nullptr;  // second arrival: restore and go right
>                 cur = cur->right;
>             }
>         }
>         return result;
>     }
> };
> ```

---
[[041-word-break|← Prev]] · [[00-index|All Problems]] · [[043-letter-combinations-of-a-phone-number|Next →]]
