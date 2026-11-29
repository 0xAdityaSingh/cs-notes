---
number: 80
title: "Check if Two Trees are Identical"
difficulty: Core
topics: [Binary Trees]
tags: [dsa, binary-trees]
status: todo
---
# Check if Two Trees are Identical

<span class="badge core">Core</span> <span class="badge topic">Binary Trees</span>

> [!abstract] Problem
> Given the roots `p` and `q` of two binary trees, return `true` if they are **identical**: same structure, and the same value in every corresponding node.

## Examples

> [!example] Example 1
> **Input:** `p = [1, 2, 3]`, `q = [1, 2, 3]`
> **Output:** `true`
> ![[tree-fa8cd0dd.svg]]

> [!example] Example 2
> **Input:** `p = [1, 2]`, `q = [1, null, 2]`
> **Output:** `false`
> **Explanation:** Same values, but 2 is a left child in `p` and a right child in `q`.

> [!example] Example 3
> **Input:** `p = []`, `q = []`
> **Output:** `true`
> **Explanation:** Two empty trees are identical.

## Constraints

- `0 <= number of nodes in each tree <= 100`
- `-10^4 <= Node.val <= 10^4`

## Hints

> [!tip]- Hint 1
> A plain traversal like inorder isn't enough, because different shapes can produce the same sequence. You must also record the empty spots.

> [!tip]- Hint 2
> Recurse on both trees together: they're identical if both nodes are null, or both exist with equal values and their left subtrees and right subtrees are identical.

## Brute Force

> [!note]- Pseudo Code
> ```
> encode(node):              // preorder with null markers
>     if node is null: return "#"
>     return node.val + "," + encode(node.left) + "," + encode(node.right)
> return encode(p) == encode(q)
> ```

> [!info] Complexity
> **Time:** `O(n + m)` · **Space:** `O(n + m) for the strings`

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
>     string encode(TreeNode* node) {
>         if (!node) return "#";   // nulls make the encoding unambiguous
>         return to_string(node->val) + "," + encode(node->left) + "," + encode(node->right);
>     }
> public:
>     bool isSameTree(TreeNode* p, TreeNode* q) { return encode(p) == encode(q); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> same(p, q):
>     if p is null or q is null: return p == q
>     return p.val == q.val and same(p.left, q.left) and same(p.right, q.right)
> ```

> [!info] Complexity
> **Time:** `O(min(n, m))` · **Space:** `O(h) recursion`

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
>     bool isSameTree(TreeNode* p, TreeNode* q) {
>         if (!p || !q) return p == q;   // both null -> true; one null -> false
>         return p->val == q->val && isSameTree(p->left, q->left) && isSameTree(p->right, q->right);
>     }
> };
> ```

---
[[079-longest-common-prefix|← Prev]] · [[00-index|All Problems]] · [[081-remove-nth-node-from-the-back-of-the-ll|Next →]]
