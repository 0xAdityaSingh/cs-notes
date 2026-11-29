---
number: 254
title: "Binary Tree to Doubly Linked List"
difficulty: Core
topics: [Binary Trees]
tags: [dsa, binary-trees]
status: todo
---
# Binary Tree to Doubly Linked List

<span class="badge core">Core</span> <span class="badge topic">Binary Trees</span>

> [!abstract] Problem
> Convert a binary tree into a **doubly linked list in place**, in **in-order** sequence. Reuse the tree's pointers: `left` becomes **prev** and `right` becomes **next**. Return the head of the list (the leftmost node); the head's `left` and the tail's `right` are `null`.

## Examples

> [!example] Example 1
> **Input:** `root = [10, 12, 15, 25, 30, 36]`
> **Output:** `25 ⇄ 12 ⇄ 30 ⇄ 10 ⇄ 36 ⇄ 15`
> **Explanation:** That's the in-order sequence.
> ![[tree-891f5ef3.svg]]

> [!example] Example 2
> **Input:** `root = [1, 2, 3]`
> **Output:** `2 ⇄ 1 ⇄ 3`

> [!example] Example 3
> **Input:** `root = [5]`
> **Output:** `5`
> **Explanation:** A single node is a one-element list.

## Constraints

- `0 <= number of nodes <= 10^5`
- `0 <= Node.val <= 10^5`

## Hints

> [!tip]- Hint 1
> Collect the nodes with an in-order traversal, then wire consecutive nodes together. That uses an extra array.

> [!tip]- Hint 2
> Do it during the traversal: keep a `prev` pointer to the last node visited. When visiting `node`, set `prev.right = node` and `node.left = prev`, then `prev = node`.

## Brute Force

> [!note]- Pseudo Code
> ```
> nodes = inorder traversal into an array
> for i from 0 to n-1:
>     nodes[i].left  = (i > 0)     ? nodes[i-1] : null
>     nodes[i].right = (i < n - 1) ? nodes[i+1] : null
> return nodes[0] (or null)
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n) array`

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
>     TreeNode* bToDLL(TreeNode* root) {
>         vector<TreeNode*> nodes;
>         inorder(root, nodes);
>         int n = nodes.size();
>         for (int i = 0; i < n; i++) {                  // rewire using the saved order
>             nodes[i]->left = i > 0 ? nodes[i - 1] : nullptr;
>             nodes[i]->right = i + 1 < n ? nodes[i + 1] : nullptr;
>         }
>         return n ? nodes[0] : nullptr;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> head = null, prev = null
> visit(node):
>     if node is null: return
>     visit(node.left)
>     if prev is null: head = node
>     else: prev.right = node, node.left = prev
>     prev = node
>     visit(node.right)
> visit(root); return head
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
>     TreeNode *head = nullptr, *prev = nullptr;
>     void visit(TreeNode* node) {
>         if (!node) return;
>         visit(node->left);
>         if (!prev) head = node;                         // leftmost node starts the list
>         else { prev->right = node; node->left = prev; }
>         prev = node;
>         visit(node->right);                             // right child was saved on the stack frame
>     }
> public:
>     TreeNode* bToDLL(TreeNode* root) {
>         head = prev = nullptr;
>         visit(root);
>         return head;
>     }
> };
> ```

---
[[253-minimum-knight-moves|← Prev]] · [[00-index|All Problems]] · [[255-search-insert-position|Next →]]
