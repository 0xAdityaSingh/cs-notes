---
number: 168
title: "Postorder Traversal"
difficulty: Basic
topics: [Binary Trees]
tags: [dsa, binary-trees]
status: todo
---
# Postorder Traversal

<span class="badge basic">Basic</span> <span class="badge topic">Binary Trees</span>

> [!abstract] Problem
> Given the `root` of a binary tree, return the **postorder traversal** of its values: left subtree, then right subtree, then the node.

## Examples

> [!example] Example 1
> **Input:** `root = [1, null, 2, 3]`
> **Output:** `[3, 2, 1]`
> ![[tree-c2f21579.svg]]

> [!example] Example 2
> **Input:** `root = [1, 2, 3, 4, 5]`
> **Output:** `[4, 5, 2, 3, 1]`

> [!example] Example 3
> **Input:** `root = []`
> **Output:** `[]`
> **Explanation:** Empty tree.

## Constraints

- `0 <= number of nodes <= 100`
- `-100 <= Node.val <= 100`

## Hints

> [!tip]- Hint 1
> Recursion is three lines: recurse left, recurse right, then record the node.

> [!tip]- Hint 2
> Iteratively with one stack: push a modified preorder **node, right, left** order by visiting node → right → left, then reverse the result. Or track the last visited node to know when a node's right subtree is finished.

## Brute Force

> [!note]- Pseudo Code
> ```
> post(node):
>     if node is null: return
>     post(node.left)
>     post(node.right)
>     result.append(node.val)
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
>     void post(TreeNode* node, vector<int>& result) {
>         if (!node) return;
>         post(node->left, result);
>         post(node->right, result);
>         result.push_back(node->val);  // node after both subtrees
>     }
> public:
>     vector<int> postorderTraversal(TreeNode* root) {
>         vector<int> result;
>         post(root, result);
>         return result;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> stack = [], cur = root, last = null
> while cur != null or stack not empty:
>     if cur != null: push cur; cur = cur.left
>     else:
>         top = stack.top
>         if top.right != null and top.right != last: cur = top.right
>         else: visit top; last = top; pop
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(h) explicit stack, no recursion`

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
>     vector<int> postorderTraversal(TreeNode* root) {
>         vector<int> result;
>         stack<TreeNode*> st;
>         TreeNode *cur = root, *last = nullptr;
>         while (cur || !st.empty()) {
>             if (cur) { st.push(cur); cur = cur->left; continue; }  // go as far left as possible
>             TreeNode* top = st.top();
>             if (top->right && top->right != last) {
>                 cur = top->right;  // right subtree not done yet
>             } else {
>                 result.push_back(top->val);  // both subtrees done
>                 last = top;
>                 st.pop();
>             }
>         }
>         return result;
>     }
> };
> ```

---
[[167-find-the-intersection-point-of-y-ll|← Prev]] · [[00-index|All Problems]] · [[169-4-sum|Next →]]
