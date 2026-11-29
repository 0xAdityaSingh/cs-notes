---
number: 216
title: "Boundary Traversal"
difficulty: Core
topics: [Binary Trees]
tags: [dsa, binary-trees]
status: todo
---
# Boundary Traversal

<span class="badge core">Core</span> <span class="badge topic">Binary Trees</span>

> [!abstract] Problem
> Given the `root` of a binary tree, return its **boundary** in **anticlockwise** order, starting from the root:
> 1. The root.
> 2. The **left boundary**: the path from the root's left child going left whenever possible (right only if there is no left child), excluding leaves.
> 3. All **leaves**, from left to right.
> 4. The **right boundary**: the path from the root's right child going right whenever possible, excluding leaves, listed **bottom-up**.
>
> No node appears twice. If the root has no left child, the left boundary is empty (likewise for the right).

## Examples

> [!example] Example 1
> **Input:** `root = [1, 2, 3, 4, 5, 6, 7, null, null, 8, 9]`
> **Output:** `[1, 2, 4, 8, 9, 6, 7, 3]`
> **Explanation:** Root 1, left boundary 2, leaves 4, 8, 9, 6, 7, right boundary 3.
> ![[tree-da768c6e.svg]]

> [!example] Example 2
> **Input:** `root = [1, null, 2, null, 3]`
> **Output:** `[1, 3, 2]`
> **Explanation:** No left subtree, so the left boundary is empty. Leaf 3, then right boundary 2 bottom-up.

> [!example] Example 3
> **Input:** `root = [1]`
> **Output:** `[1]`
> **Explanation:** A single node is just the root.

## Constraints

- `1 <= number of nodes <= 10^4`
- `-10^4 <= Node.val <= 10^4`

## Hints

> [!tip]- Hint 1
> Split the answer into the four parts listed in the statement and build each one separately.

> [!tip]- Hint 2
> Walk the left boundary top-down and the right boundary top-down (then reverse it), skipping leaves in both. Collect leaves with a normal DFS, visiting left before right.

## Brute Force

> [!note]- Pseudo Code
> ```
> if root is a leaf: return [root]
> left  = nodes on the left boundary path (including the final leaf)
> right = nodes on the right boundary path (including the final leaf)
> leaves = every leaf found by a full DFS
> seen = set; result = []
> add(node): if node not in seen: seen.add(node), result.append(node.val)
> add(root)
> for node in left (top-down): add(node) unless it is a leaf
> for leaf in leaves: add(leaf)
> for node in reversed(right): add(node) unless it is a leaf
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n) for the paths, leaf list and seen set`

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
>     bool leaf(TreeNode* n) { return !n->left && !n->right; }
>     void leaves(TreeNode* n, vector<TreeNode*>& out) {
>         if (!n) return;
>         if (leaf(n)) { out.push_back(n); return; }
>         leaves(n->left, out);
>         leaves(n->right, out);
>     }
> public:
>     vector<int> boundary(TreeNode* root) {
>         if (!root) return {};
>         if (leaf(root)) return {root->val};
>         vector<TreeNode*> left, right, lv;
>         for (TreeNode* c = root->left; c; c = c->left ? c->left : c->right) left.push_back(c);
>         for (TreeNode* c = root->right; c; c = c->right ? c->right : c->left) right.push_back(c);
>         leaves(root, lv);
>         unordered_set<TreeNode*> seen;  // the path lists overlap with the leaves
>         vector<int> res;
>         auto add = [&](TreeNode* n) { if (seen.insert(n).second) res.push_back(n->val); };
>         add(root);
>         for (TreeNode* n : left) if (!leaf(n)) add(n);
>         for (TreeNode* n : lv) add(n);
>         for (int i = (int)right.size() - 1; i >= 0; i--) if (!leaf(right[i])) add(right[i]);
>         return res;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> if root is a leaf: return [root.val]
> res = [root.val]
> c = root.left
> while c: if c is not a leaf: res.append(c.val); c = c.left or c.right
> addLeaves(root)                      // DFS, left before right
> stack = []
> c = root.right
> while c: if c is not a leaf: stack.push(c.val); c = c.right or c.left
> append stack in reverse (bottom-up)
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(h) recursion + O(h) for the right boundary`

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
>     bool leaf(TreeNode* n) { return !n->left && !n->right; }
>     void addLeaves(TreeNode* n, vector<int>& res) {
>         if (!n) return;
>         if (leaf(n)) { res.push_back(n->val); return; }
>         addLeaves(n->left, res);
>         addLeaves(n->right, res);
>     }
> public:
>     vector<int> boundary(TreeNode* root) {
>         if (!root) return {};
>         vector<int> res = {root->val};
>         if (leaf(root)) return res;
>         for (TreeNode* c = root->left; c; c = c->left ? c->left : c->right)
>             if (!leaf(c)) res.push_back(c->val);
>         addLeaves(root, res);
>         vector<int> rb;
>         for (TreeNode* c = root->right; c; c = c->right ? c->right : c->left)
>             if (!leaf(c)) rb.push_back(c->val);
>         res.insert(res.end(), rb.rbegin(), rb.rend());  // right boundary bottom-up
>         return res;
>     }
> };
> ```

---
[[215-maximum-points-on-a-line|← Prev]] · [[00-index|All Problems]] · [[217-stock-span-problem|Next →]]
