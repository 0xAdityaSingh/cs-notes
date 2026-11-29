---
number: 53
title: "Check for Balanced Binary Tree"
difficulty: Core
topics: [Binary Trees]
tags: [dsa, binary-trees]
status: todo
---
# Check for Balanced Binary Tree

<span class="badge core">Core</span> <span class="badge topic">Binary Trees</span>

> [!abstract] Problem
> Given the `root` of a binary tree, return `true` if it is **height-balanced**: for **every** node, the heights of its left and right subtrees differ by at most 1.

## Examples

> [!example] Example 1
> **Input:** `root = [3, 9, 20, null, null, 15, 7]`
> **Output:** `true`
> ![[tree-e9e54cc1.svg]]

> [!example] Example 2
> **Input:** `root = [1, 2, 2, 3, 3, null, null, 4, 4]`
> **Output:** `false`
> **Explanation:** Node 1's left subtree has height 3, its right subtree height 1.
> ![[tree-84709535.svg]]

> [!example] Example 3
> **Input:** `root = []`
> **Output:** `true`
> **Explanation:** An empty tree is balanced.

## Constraints

- `0 <= number of nodes <= 5000`
- `-10^4 <= Node.val <= 10^4`

## Hints

> [!tip]- Hint 1
> Write a `height(node)` function. A tree is balanced if the root's subtrees differ by at most 1 **and** both subtrees are balanced themselves.

> [!tip]- Hint 2
> That recomputes heights over and over. Instead, let one post-order DFS return the height, or **-1** as soon as any subtree is unbalanced, and pass the -1 straight up.

## Brute Force

> [!note]- Pseudo Code
> ```
> height(node): null -> 0, else 1 + max(height(left), height(right))
> isBalanced(node):
>     if node is null: return true
>     if |height(node.left) - height(node.right)| > 1: return false
>     return isBalanced(node.left) and isBalanced(node.right)
> ```

> [!info] Complexity
> **Time:** `O(n²) worst case (skewed tree)` · **Space:** `O(h) recursion`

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
>     int height(TreeNode* node) {
>         return node ? 1 + max(height(node->left), height(node->right)) : 0;
>     }
> public:
>     bool isBalanced(TreeNode* root) {
>         if (!root) return true;
>         if (abs(height(root->left) - height(root->right)) > 1) return false;  // heights recomputed per node
>         return isBalanced(root->left) && isBalanced(root->right);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> check(node):          // height of node, or -1 if unbalanced anywhere below
>     if node is null: return 0
>     l = check(node.left);  if l == -1: return -1
>     r = check(node.right); if r == -1: return -1
>     if |l - r| > 1: return -1
>     return 1 + max(l, r)
> return check(root) != -1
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
>     int check(TreeNode* node) {
>         if (!node) return 0;
>         int l = check(node->left);
>         if (l == -1) return -1;
>         int r = check(node->right);
>         if (r == -1) return -1;
>         if (abs(l - r) > 1) return -1;  // unbalanced: stop early
>         return 1 + max(l, r);
>     }
> public:
>     bool isBalanced(TreeNode* root) { return check(root) != -1; }
> };
> ```

---
[[052-valid-anagram|← Prev]] · [[00-index|All Problems]] · [[054-task-scheduler|Next →]]
