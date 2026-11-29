---
number: 182
title: "Pre, Post, Inorder in One Traversal"
difficulty: Core
topics: [Binary Trees, Stack & Queues]
tags: [dsa, binary-trees, stack-queues]
status: todo
---
# Pre, Post, Inorder in One Traversal

<span class="badge core">Core</span> <span class="badge topic">Binary Trees</span> <span class="badge topic">Stack & Queues</span>

> [!abstract] Problem
> Given the `root` of a binary tree, return `[inorder, preorder, postorder]`, all three traversals, computed in a **single pass** over the tree.

## Examples

> [!example] Example 1
> **Input:** `root = [1, 2, 3, 4, 5, 6, 7]`
> **Output:** in `[4,2,5,1,6,3,7]`, pre `[1,2,4,5,3,6,7]`, post `[4,5,2,6,7,3,1]`
> ![[tree-01ff6e03.svg]]

> [!example] Example 2
> **Input:** `root = [1, null, 2]`
> **Output:** in `[1,2]`, pre `[1,2]`, post `[2,1]`

> [!example] Example 3
> **Input:** `root = []`
> **Output:** `[[], [], []]`
> **Explanation:** Empty tree.

## Constraints

- `0 <= number of nodes <= 10^5`
- `-10^5 <= Node.val <= 10^5`

## Hints

> [!tip]- Hint 1
> Three separate traversals visit every node three times; the question is whether one walk can produce all three orders.

> [!tip]- Hint 2
> Push `(node, state)` on a stack. State 1: record **pre**, push the left child. State 2: record **in**, push the right child. State 3: record **post** and pop. Each node passes through all three states once.

## Brute Force

> [!note]- Pseudo Code
> ```
> in   = recursive inorder(root)
> pre  = recursive preorder(root)
> post = recursive postorder(root)
> return [in, pre, post]
> ```

> [!info] Complexity
> **Time:** `O(n) (three passes)` · **Space:** `O(h) recursion`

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
>     void in(TreeNode* n, vector<int>& o) { if (!n) return; in(n->left, o); o.push_back(n->val); in(n->right, o); }
>     void pre(TreeNode* n, vector<int>& o) { if (!n) return; o.push_back(n->val); pre(n->left, o); pre(n->right, o); }
>     void post(TreeNode* n, vector<int>& o) { if (!n) return; post(n->left, o); post(n->right, o); o.push_back(n->val); }
> public:
>     vector<vector<int>> treeTraversal(TreeNode* root) {
>         vector<vector<int>> res(3);
>         in(root, res[0]); pre(root, res[1]); post(root, res[2]);  // three separate walks
>         return res;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> stack = [(root, 1)]
> while stack:
>     (node, s) = stack.top
>     if s == 1: pre.append(node); top.s = 2; push (node.left, 1) if any
>     elif s == 2: in.append(node); top.s = 3; push (node.right, 1) if any
>     else: post.append(node); pop
> ```

> [!info] Complexity
> **Time:** `O(n) (one pass)` · **Space:** `O(h)`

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
>     vector<vector<int>> treeTraversal(TreeNode* root) {
>         vector<int> in, pre, post;
>         stack<pair<TreeNode*, int>> st;
>         if (root) st.push({root, 1});
>         while (!st.empty()) {
>             auto& [node, state] = st.top();
>             if (state == 1) {
>                 pre.push_back(node->val); state = 2;
>                 if (node->left) st.push({node->left, 1});
>             } else if (state == 2) {
>                 in.push_back(node->val); state = 3;
>                 if (node->right) st.push({node->right, 1});
>             } else {
>                 post.push_back(node->val); st.pop();
>             }
>         }
>         return {in, pre, post};
>     }
> };
> ```

---
[[181-traversal-techniques|← Prev]] · [[00-index|All Problems]] · [[183-delete-node-in-a-linked-list-o-1|Next →]]
