---
number: 32
title: "Inorder Traversal"
difficulty: Basic
topics: [Binary Trees]
tags: [dsa, binary-trees]
status: todo
---
# Inorder Traversal

<span class="badge basic">Basic</span> <span class="badge topic">Binary Trees</span>

> [!abstract] Problem
> Given the `root` of a binary tree, return the **inorder traversal** of its values: left subtree, then the node, then right subtree.

## Examples

> [!example] Example 1
> **Input:** `root = [1, null, 2, 3]`
> **Output:** `[1, 3, 2]`
> ![[tree-c2f21579.svg]]

> [!example] Example 2
> **Input:** `root = [1, 2, 3, 4, 5]`
> **Output:** `[4, 2, 5, 1, 3]`

> [!example] Example 3
> **Input:** `root = []`
> **Output:** `[]`

## Constraints

- `0 <= number of nodes <= 100`
- `-100 <= Node.val <= 100`

## Hints

> [!tip]- Hint 1
> The recursive version is three lines. The iterative one uses an explicit stack: push left children until you hit `null`, then visit and go right.

> [!tip]- Hint 2
> **Morris traversal** uses O(1) space: before descending left, point the rightmost node of the left subtree back to the current node so you can return without a stack.

## Brute Force

> [!note]- Pseudo Code
> ```
> inorder(node):
>     if node is null: return
>     inorder(node.left)
>     result.append(node.val)
>     inorder(node.right)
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
>     void inorder(TreeNode* node, vector<int>& result) {
>         if (!node) return;
>         inorder(node->left, result);
>         result.push_back(node->val);
>         inorder(node->right, result);
>     }
> public:
>     vector<int> inorderTraversal(TreeNode* root) {
>         vector<int> result;
>         inorder(root, result);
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
>             pred.right = cur          // thread back to cur
>             cur = cur.left
>         else:
>             pred.right = null         // remove the thread
>             visit cur, cur = cur.right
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
>     vector<int> inorderTraversal(TreeNode* root) {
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
>                 pred->right = cur;  // thread: come back here after the left subtree
>                 cur = cur->left;
>             } else {
>                 pred->right = nullptr;  // left subtree done, restore the tree
>                 result.push_back(cur->val);
>                 cur = cur->right;
>             }
>         }
>         return result;
>     }
> };
> ```

---
[[031-find-median-from-data-stream|← Prev]] · [[00-index|All Problems]] · [[033-kth-smallest-and-largest-element-in-bst|Next →]]
