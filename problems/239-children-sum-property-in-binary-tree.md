---
number: 239
title: "Children Sum Property in Binary Tree"
difficulty: Core
topics: [Binary Trees]
tags: [dsa, binary-trees]
status: todo
---
# Children Sum Property in Binary Tree

<span class="badge core">Core</span> <span class="badge topic">Binary Trees</span>

> [!abstract] Problem
> Given the `root` of a binary tree, change node values so the tree satisfies the **children sum property**: every node that has at least one child must equal the **sum of its children's values** (a missing child counts as 0).
> - You may only **increase** values (by any amount); you can't decrease any node.
> - You can't change the tree's structure.
> - Modify the tree in place. Any valid result is accepted.

## Examples

> [!example] Example 1
> **Input:** `root = [50, 7, 2, 3, 5, 1, 30]`
> **Output:** e.g. `[50, 8, 42, 3, 5, 12, 30]`
> **Explanation:** Raise 7 to 3 + 5 = 8; raise 2 and its children so that 50 = 8 + 42 and 42 = 12 + 30.
> ![[tree-c7167ece.svg]]

> [!example] Example 2
> **Input:** `root = [2, 35, 10, 2, 3, 5, 2]`
> **Output:** e.g. `[45, 35, 10, 30, 5, 8, 2]`
> **Explanation:** Raise children where they're too small, then set each parent to the sum.
> ![[tree-f5aa8767.svg]]

> [!example] Example 3
> **Input:** `root = [5]`
> **Output:** `[5]`
> **Explanation:** A leaf has no children, so it already satisfies the property.

## Constraints

- `1 <= number of nodes <= 10^4`
- `1 <= Node.val <= 10^3`

## Hints

> [!tip]- Hint 1
> Fixing a parent by raising it is easy, but then its own parent may need more. Raising a child to match its parent can be pushed down the tree first.

> [!tip]- Hint 2
> Go top-down: if the children together are smaller than the node, raise them to the node's value. Recurse, then on the way back up set each node to the sum of its (now large enough) children.

## Brute Force

> [!note]- Pseudo Code
> ```
> M = the largest value in the tree
> post-order:
>     leaf: set its value to M              // never a decrease
>     internal node: value = left value + right value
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
>     int maxVal(TreeNode* n) { return n ? max({n->val, maxVal(n->left), maxVal(n->right)}) : 0; }
>     int fill(TreeNode* n, int M) {
>         if (!n) return 0;
>         if (!n->left && !n->right) return n->val = M;  // inflate every leaf
>         return n->val = fill(n->left, M) + fill(n->right, M);
>     }
> public:
>     void changeTree(TreeNode* root) {
>         fill(root, maxVal(root));  // values grow with subtree size
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> change(node):
>     if node is null: return
>     kids = (left ? left.val : 0) + (right ? right.val : 0)
>     if kids >= node.val: node.val = kids
>     else: set each existing child's value to node.val      // push the deficit down
>     change(left), change(right)
>     if node has a child: node.val = (left ? left.val : 0) + (right ? right.val : 0)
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
> public:
>     void changeTree(TreeNode* root) {
>         if (!root) return;
>         int kids = (root->left ? root->left->val : 0) + (root->right ? root->right->val : 0);
>         if (kids >= root->val) root->val = kids;
>         else {                                // children too small: raise them first
>             if (root->left) root->left->val = root->val;
>             if (root->right) root->right->val = root->val;
>         }
>         changeTree(root->left);
>         changeTree(root->right);
>         if (root->left || root->right)        // children are final now
>             root->val = (root->left ? root->left->val : 0) + (root->right ? root->right->val : 0);
>     }
> };
> ```

---
[[238-network-delay-time|← Prev]] · [[00-index|All Problems]] · [[240-rat-in-a-maze|Next →]]
