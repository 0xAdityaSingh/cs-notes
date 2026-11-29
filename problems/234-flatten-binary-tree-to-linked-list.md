---
number: 234
title: "Flatten Binary Tree to Linked List"
difficulty: Pro
topics: [Binary Trees]
tags: [dsa, binary-trees]
status: todo
---
# Flatten Binary Tree to Linked List

<span class="badge pro">Pro</span> <span class="badge topic">Binary Trees</span>

> [!abstract] Problem
> Given the `root` of a binary tree, flatten it **in place** into a "linked list":
> - Use the same `TreeNode` objects: each node's `right` pointer points to the next node, and every `left` pointer is `null`.
> - The order of nodes must match a **preorder traversal** of the original tree.

## Examples

> [!example] Example 1
> **Input:** `root = [1, 2, 5, 3, 4, null, 6]`
> **Output:** `[1, null, 2, null, 3, null, 4, null, 5, null, 6]`
> **Explanation:** Preorder is `1, 2, 3, 4, 5, 6`; each node's right pointer goes to the next one.
> ![[tree-9dfb03e0.svg]]

> [!example] Example 2
> **Input:** `root = []`
> **Output:** `[]`
> **Explanation:** An empty tree stays empty.

> [!example] Example 3
> **Input:** `root = [0]`
> **Output:** `[0]`
> **Explanation:** A single node is already flat.

## Constraints

- `0 <= number of nodes <= 2000`
- `-100 <= Node.val <= 100`

## Hints

> [!tip]- Hint 1
> The simplest version: record the preorder sequence of nodes in an array, then relink them one after another. Can you avoid the array?

> [!tip]- Hint 2
> For each node with a left subtree, the **rightmost node of that left subtree** comes just before the node's right subtree in preorder. Hang the right subtree there, move the left subtree to the right, and continue.

## Brute Force

> [!note]- Pseudo Code
> ```
> nodes = preorder traversal of the tree (as a list of node pointers)
> for i from 0 to len(nodes) - 1:
>     nodes[i].left = null
>     nodes[i].right = nodes[i + 1] if it exists, else null
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n) for the node list`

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
>     void preorder(TreeNode* node, vector<TreeNode*>& out) {
>         if (!node) return;
>         out.push_back(node);
>         preorder(node->left, out);
>         preorder(node->right, out);
>     }
> public:
>     void flatten(TreeNode* root) {
>         vector<TreeNode*> nodes;
>         preorder(root, nodes);
>         for (size_t i = 0; i < nodes.size(); i++) {
>             nodes[i]->left = nullptr;
>             nodes[i]->right = i + 1 < nodes.size() ? nodes[i + 1] : nullptr;
>         }
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> cur = root
> while cur != null:
>     if cur.left != null:
>         pred = rightmost node of cur.left
>         pred.right = cur.right        // right subtree follows the left subtree
>         cur.right = cur.left
>         cur.left = null
>     cur = cur.right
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
>     void flatten(TreeNode* root) {
>         TreeNode* cur = root;
>         while (cur) {
>             if (cur->left) {
>                 TreeNode* pred = cur->left;
>                 while (pred->right) pred = pred->right;  // last node of the left subtree in preorder
>                 pred->right = cur->right;
>                 cur->right = cur->left;
>                 cur->left = nullptr;
>             }
>             cur = cur->right;
>         }
>     }
> };
> ```

---
[[233-set-difference-of-two-arrays|← Prev]] · [[00-index|All Problems]] · [[235-flattening-of-ll|Next →]]
