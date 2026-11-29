---
number: 301
title: "Boundary of Binary Tree"
difficulty: Core
topics: [Binary Trees]
tags: [dsa, binary-trees]
status: todo
---
# Boundary of Binary Tree

<span class="badge core">Core</span> <span class="badge topic">Binary Trees</span>

> [!abstract] Problem
> Return the values on the **boundary** of a binary tree, going anti-clockwise from the root:
> 1. The **root**.
> 2. The **left boundary**: starting at `root.left`, keep moving to the left child (or to the right child when there is no left child). Leaves are not part of it. If the root has no left child, the left boundary is empty.
> 3. All **leaves**, from left to right.
> 4. The **right boundary** in **reverse** order: defined like the left boundary on the right side, again excluding leaves.
>
> A root that is itself a leaf is listed once.

## Examples

> [!example] Example 1
> **Input:** `root = [1, 2, 3, 4, 5, 6, null, null, null, 7, 8, 9, 10]`
> **Output:** `[1, 2, 4, 7, 8, 9, 10, 6, 3]`
> **Explanation:** Left boundary `2`; leaves `4, 7, 8, 9, 10`; right boundary `3, 6` reversed.
> ![[tree-63a38528.svg]]

> [!example] Example 2
> **Input:** `root = [1, null, 2, 3, 4]`
> **Output:** `[1, 3, 4, 2]`
> **Explanation:** No left child, so the left boundary is empty; leaves `3, 4`; right boundary `2`.
> ![[tree-5c2b915e.svg]]

> [!example] Example 3
> **Input:** `root = [1]`
> **Output:** `[1]`
> **Explanation:** The root alone.

## Constraints

- `1 <= number of nodes <= 10^4`
- `-1000 <= Node.val <= 1000`

## Hints

> [!tip]- Hint 1
> The boundary is three separate walks: down the left edge, along the leaves, and up the right edge. The trouble is not counting a node twice where the walks meet.

> [!tip]- Hint 2
> Skip leaves in both edge walks and handle the root separately. Then the three walks never overlap and you can just concatenate them.

## Brute Force

> [!note]- Pseudo Code
> ```
> seen = set of nodes, out = []
> add(node): if node not in seen: seen.add(node); out.append(node.val)
> add(root)
> walk the left edge from root.left (left child, else right child), adding non-leaves
> collect every leaf by a full DFS, left to right, adding each
> walk the right edge from root.right, push non-leaves on a stack; pop and add them
> return out
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n) (the seen set)`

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
>     unordered_set<TreeNode*> seen;
>     vector<int> out;
>     bool leaf(TreeNode* t) { return !t->left && !t->right; }
>     void add(TreeNode* t) { if (seen.insert(t).second) out.push_back(t->val); }
>     void leaves(TreeNode* t) {
>         if (!t) return;
>         if (leaf(t)) add(t);
>         leaves(t->left); leaves(t->right);
>     }
> public:
>     vector<int> boundaryOfBinaryTree(TreeNode* root) {
>         seen.clear(); out.clear();
>         if (!root) return out;
>         add(root);
>         for (TreeNode* t = root->left; t && !leaf(t); t = t->left ? t->left : t->right) add(t);
>         leaves(root);  // the set filters the root if it is a leaf
>         vector<TreeNode*> right;
>         for (TreeNode* t = root->right; t && !leaf(t); t = t->right ? t->right : t->left) right.push_back(t);
>         for (auto it = right.rbegin(); it != right.rend(); ++it) add(*it);
>         return out;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> if root is a leaf: return [root.val]
> out = [root.val]
> t = root.left
> while t and t is not a leaf: out.append(t.val); t = t.left or t.right
> addLeaves(root)                       // DFS, append leaves left to right
> stack = []
> t = root.right
> while t and t is not a leaf: stack.push(t.val); t = t.right or t.left
> append stack in reverse
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(h) recursion + output`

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
>     bool leaf(TreeNode* t) { return !t->left && !t->right; }
>     void leaves(TreeNode* t, vector<int>& out) {
>         if (!t) return;
>         if (leaf(t)) { out.push_back(t->val); return; }
>         leaves(t->left, out);
>         leaves(t->right, out);
>     }
> public:
>     vector<int> boundaryOfBinaryTree(TreeNode* root) {
>         vector<int> out;
>         if (!root) return out;
>         out.push_back(root->val);
>         if (leaf(root)) return out;  // don't list it again as a leaf
>         for (TreeNode* t = root->left; t && !leaf(t); t = t->left ? t->left : t->right) out.push_back(t->val);
>         leaves(root, out);
>         vector<int> right;
>         for (TreeNode* t = root->right; t && !leaf(t); t = t->right ? t->right : t->left) right.push_back(t->val);
>         out.insert(out.end(), right.rbegin(), right.rend());
>         return out;
>     }
> };
> ```

---
[[300-next-greater-element-2|← Prev]] · [[00-index|All Problems]] · [[302-optimal-account-balancing|Next →]]
