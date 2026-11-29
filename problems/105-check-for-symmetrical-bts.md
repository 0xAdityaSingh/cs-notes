---
number: 105
title: "Check for Symmetrical BTs"
difficulty: Core
topics: [Binary Trees]
tags: [dsa, binary-trees]
status: todo
---
# Check for Symmetrical BTs

<span class="badge core">Core</span> <span class="badge topic">Binary Trees</span>

> [!abstract] Problem
> Given the `root` of a binary tree, return `true` if the tree is a **mirror image of itself** around its centre, otherwise `false`.

## Examples

> [!example] Example 1
> **Input:** `root = [1, 2, 2, 3, 4, 4, 3]`
> **Output:** `true`
> ![[tree-d380672b.svg]]

> [!example] Example 2
> **Input:** `root = [1, 2, 2, null, 3, null, 3]`
> **Output:** `false`
> **Explanation:** Both `3`s are right children, so the shapes don't mirror.
> ![[tree-fdd2e4c8.svg]]

> [!example] Example 3
> **Input:** `root = [1]`
> **Output:** `true`
> **Explanation:** A single node is symmetric.

## Constraints

- `1 <= number of nodes <= 1000`
- `-100 <= Node.val <= 100`

## Hints

> [!tip]- Hint 1
> Level by level, the values (with gaps marked) must read the same forwards and backwards.

> [!tip]- Hint 2
> Compare the tree with its own mirror: two subtrees `a` and `b` mirror each other if their roots match, `a.left` mirrors `b.right`, and `a.right` mirrors `b.left`.

## Brute Force

> [!note]- Pseudo Code
> ```
> level = [root]
> while level has a non-null node:
>     vals = for each node: its value, or a NULL marker
>     if vals is not a palindrome: return false
>     next = for each non-null node: node.left, node.right
>     level = next
> return true
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n) per level`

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
>     bool isSymmetric(TreeNode* root) {
>         vector<TreeNode*> level = {root};
>         while (any_of(level.begin(), level.end(), [](TreeNode* t) { return t != nullptr; })) {
>             vector<long long> vals;
>             vector<TreeNode*> next;
>             for (TreeNode* t : level) {
>                 vals.push_back(t ? t->val : LLONG_MIN);  // LLONG_MIN marks a gap
>                 if (t) { next.push_back(t->left); next.push_back(t->right); }
>             }
>             if (!equal(vals.begin(), vals.begin() + vals.size() / 2, vals.rbegin())) return false;
>             level = next;
>         }
>         return true;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> isSymmetric(root): return root is null or mirror(root.left, root.right)
> mirror(a, b):
>     if a is null or b is null: return a == b
>     return a.val == b.val and mirror(a.left, b.right) and mirror(a.right, b.left)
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
>     bool mirror(TreeNode* a, TreeNode* b) {
>         if (!a || !b) return a == b;
>         return a->val == b->val && mirror(a->left, b->right) && mirror(a->right, b->left);  // outer and inner pairs
>     }
> public:
>     bool isSymmetric(TreeNode* root) { return !root || mirror(root->left, root->right); }
> };
> ```

---
[[104-assign-cookies|← Prev]] · [[00-index|All Problems]] · [[106-longest-repeating-character-replacement|Next →]]
