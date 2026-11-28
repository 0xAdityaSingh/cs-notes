---
number: 13
title: "Search in BST"
difficulty: Basic
topics: [Binary Search Trees]
tags: [dsa, binary-search-trees]
status: todo
---
# Search in BST

<span class="badge basic">Basic</span> <span class="badge topic">Binary Search Trees</span>

> [!abstract] Problem
> Given the `root` of a binary search tree and an integer `val`, return the **subtree rooted at the node** whose value equals `val`. If no such node exists, return `null`.

## Examples

> [!example] Example 1
> **Input:** `root = [4, 2, 7, 1, 3]`, `val = 2`
> **Output:** `[2, 1, 3]`
> **Explanation:** Node 2 and its children.
> ![[tree-3f536853.svg]]

> [!example] Example 2
> **Input:** `root = [4, 2, 7, 1, 3]`, `val = 5`
> **Output:** `[]`
> **Explanation:** 5 isn't in the tree.

> [!example] Example 3
> **Input:** `root = [8]`, `val = 8`
> **Output:** `[8]`
> **Explanation:** The root itself.

## Constraints

- `1 <= number of nodes <= 5000`
- `1 <= Node.val, val <= 10^7`
- All values are unique.

## Hints

> [!tip]- Hint 1
> A plain tree search visits every node. What does the BST property tell you at each step?

> [!tip]- Hint 2
> If `val < node.val`, it can only be in the **left** subtree; if greater, only the **right**. Walk down one path.

## Brute Force

> [!note]- Pseudo Code
> ```
> search(node):
>     if node is null: return null
>     if node.val == val: return node
>     left = search(node.left)
>     if left != null: return left
>     return search(node.right)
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
>     TreeNode* searchBST(TreeNode* root, int val) {
>         if (!root || root->val == val) return root;
>         TreeNode* left = searchBST(root->left, val);  // ignores ordering, checks both sides
>         return left ? left : searchBST(root->right, val);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> node = root
> while node != null and node.val != val:
>     if val < node.val: node = node.left
>     else: node = node.right
> return node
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
>     TreeNode* searchBST(TreeNode* root, int val) {
>         while (root && root->val != val)
>             root = val < root->val ? root->left : root->right;  // go one way only
>         return root;
>     }
> };
> ```

---
[[012-kadanes-algorithm|← Prev]] · [[00-index|All Problems]] · [[014-count-the-number-of-set-bits|Next →]]
