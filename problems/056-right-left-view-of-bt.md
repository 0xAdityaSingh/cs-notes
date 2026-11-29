---
number: 56
title: "Right/Left View of Binary Tree"
difficulty: Core
topics: [Binary Trees]
tags: [dsa, binary-trees]
status: todo
---
# Right/Left View of Binary Tree

<span class="badge core">Core</span> <span class="badge topic">Binary Trees</span>

> [!abstract] Problem
> Imagine standing on the **right side** of a binary tree. Return the values of the nodes you can see, from top to bottom: the **last** node on each level.
>
> The **left view** is the mirror version: the **first** node on each level. The same techniques work with left and right swapped.

## Examples

> [!example] Example 1
> **Input:** `root = [1, 2, 3, null, 5, null, 4]`
> **Output:** `[1, 3, 4]`
> **Explanation:** Right view. The left view would be `[1, 2, 5]`.
> ![[tree-9b65587f.svg]]

> [!example] Example 2
> **Input:** `root = [1, 2, 3, 4]`
> **Output:** `[1, 3, 4]`
> **Explanation:** Node 4 is on the left, but it's the only node on level 3, so it's visible from the right.

> [!example] Example 3
> **Input:** `root = []`
> **Output:** `[]`

## Constraints

- `0 <= number of nodes <= 100`
- `-100 <= Node.val <= 100`

## Hints

> [!tip]- Hint 1
> Each level contributes exactly one value. If you can list the nodes of each level, take the last one.

> [!tip]- Hint 2
> Do a DFS that visits the **right child first** and carries the depth. The first node you reach at each new depth is the one visible from the right. For the left view, visit the left child first.

## Brute Force

> [!note]- Pseudo Code
> ```
> h = height(root)
> for d from 1 to h:
>     walk the whole tree, remembering the last node seen at depth d (left to right)
>     append it
> ```

> [!info] Complexity
> **Time:** `O(n · h), up to O(n²) for a skewed tree` · **Space:** `O(h) recursion`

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
>     int height(TreeNode* n) { return n ? 1 + max(height(n->left), height(n->right)) : 0; }
>     void lastAt(TreeNode* n, int d, int& last) {   // left-to-right walk; the final write wins
>         if (!n) return;
>         if (d == 1) { last = n->val; return; }
>         lastAt(n->left, d - 1, last);
>         lastAt(n->right, d - 1, last);
>     }
> public:
>     vector<int> rightSideView(TreeNode* root) {
>         vector<int> view;
>         int h = height(root);
>         for (int d = 1; d <= h; d++) {  // one full traversal per level
>             int last = 0;
>             lastAt(root, d, last);
>             view.push_back(last);
>         }
>         return view;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> view = []
> dfs(node, depth):
>     if node is null: return
>     if depth == view.size: view.append(node.val)   // first node seen at this depth
>     dfs(node.right, depth + 1)                     // right first (left first for the left view)
>     dfs(node.left, depth + 1)
> dfs(root, 0)
> return view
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
>     void dfs(TreeNode* node, int depth, vector<int>& view) {
>         if (!node) return;
>         if (depth == (int)view.size()) view.push_back(node->val);  // first visit to this depth
>         dfs(node->right, depth + 1, view);  // swap these two calls for the left view
>         dfs(node->left, depth + 1, view);
>     }
> public:
>     vector<int> rightSideView(TreeNode* root) {
>         vector<int> view;
>         dfs(root, 0, view);
>         return view;
>     }
> };
> ```

---
[[055-lca-in-bst|← Prev]] · [[00-index|All Problems]] · [[057-sliding-window-maximum|Next →]]
