---
number: 171
title: "Morris Inorder Traversal"
difficulty: Pro
topics: [Binary Trees]
tags: [dsa, binary-trees]
status: todo
---
# Morris Inorder Traversal

<span class="badge pro">Pro</span> <span class="badge topic">Binary Trees</span>

> [!abstract] Problem
> Given the `root` of a binary tree, return its **inorder traversal** (left, node, right) using **O(1) extra space**: no recursion and no explicit stack.
> - The tree must be restored to its original shape when you finish.

## Examples

> [!example] Example 1
> **Input:** `root = [1, 2, 3, 4, 5]`
> **Output:** `[4, 2, 5, 1, 3]`
> ![[tree-6e00a9d0.svg]]

> [!example] Example 2
> **Input:** `root = [1, null, 2, 3]`
> **Output:** `[1, 3, 2]`
> **Explanation:** 2 is the right child of 1, and 3 is the left child of 2.

> [!example] Example 3
> **Input:** `root = []`
> **Output:** `[]`
> **Explanation:** Empty tree.

## Constraints

- `0 <= number of nodes <= 10^5`
- `-10^5 <= Node.val <= 10^5`

## Hints

> [!tip]- Hint 1
> A recursive or stack-based inorder needs O(h) memory to remember the way back up. Where else could that 'way back' be stored?

> [!tip]- Hint 2
> Before going into a left subtree, make its **rightmost node** point back to the current node (a temporary thread). When you arrive at the current node a second time through that thread, remove it and visit the node.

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
>     void inorder(TreeNode* node, vector<int>& out) {
>         if (!node) return;
>         inorder(node->left, out);
>         out.push_back(node->val);
>         inorder(node->right, out);
>     }
> public:
>     vector<int> getInorder(TreeNode* root) {
>         vector<int> out;
>         inorder(root, out);
>         return out;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> cur = root
> while cur != null:
>     if cur.left is null:
>         visit cur; cur = cur.right
>     else:
>         pred = rightmost node of cur.left (stop if pred.right == cur)
>         if pred.right is null:
>             pred.right = cur          // create thread
>             cur = cur.left
>         else:
>             pred.right = null         // remove thread
>             visit cur; cur = cur.right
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
>     vector<int> getInorder(TreeNode* root) {
>         vector<int> out;
>         TreeNode* cur = root;
>         while (cur) {
>             if (!cur->left) { out.push_back(cur->val); cur = cur->right; continue; }
>             TreeNode* pred = cur->left;
>             while (pred->right && pred->right != cur) pred = pred->right;
>             if (!pred->right) {
>                 pred->right = cur;      // thread back to cur
>                 cur = cur->left;
>             } else {
>                 pred->right = nullptr;  // left subtree done: restore and visit
>                 out.push_back(cur->val);
>                 cur = cur->right;
>             }
>         }
>         return out;
>     }
> };
> ```

---
[[170-minimum-insertions-to-make-string-palindrome|← Prev]] · [[00-index|All Problems]] · [[172-kmp-algorithm-or-lps-array|Next →]]
