---
number: 195
title: "Print Root to Leaf Paths in a Binary Tree"
difficulty: Core
topics: [Binary Trees]
tags: [dsa, binary-trees]
status: todo
---
# Print Root to Leaf Paths in a Binary Tree

<span class="badge core">Core</span> <span class="badge topic">Binary Trees</span>

> [!abstract] Problem
> Given the `root` of a binary tree, return **every path from the root to a leaf**, as lists of node values.
> - Return the paths in left-to-right order of their leaves.

## Examples

> [!example] Example 1
> **Input:** `root = [1, 2, 3, null, 5, null, 4]`
> **Output:** `[[1, 2, 5], [1, 3, 4]]`
> ![[tree-9b65587f.svg]]

> [!example] Example 2
> **Input:** `root = [1, 2, 3, 4, 5]`
> **Output:** `[[1, 2, 4], [1, 2, 5], [1, 3]]`

> [!example] Example 3
> **Input:** `root = [7]`
> **Output:** `[[7]]`
> **Explanation:** The root is itself a leaf.

## Constraints

- `1 <= number of nodes <= 3000`
- `-1000 <= Node.val <= 1000`

## Hints

> [!tip]- Hint 1
> A leaf's path is its chain of ancestors. If you knew each node's parent, you could walk up from every leaf.

> [!tip]- Hint 2
> Do one DFS carrying the current path: push the node, record the path at a leaf, recurse, then **pop** (backtrack).

## Brute Force

> [!note]- Pseudo Code
> ```
> record parent of every node (BFS)
> for each leaf in left-to-right order:
>     walk parent links up to the root, then reverse the walk
>     append it as one path
> ```

> [!info] Complexity
> **Time:** `O(n · h)` · **Space:** `O(n)`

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
>     void leaves(TreeNode* n, vector<TreeNode*>& out) {
>         if (!n) return;
>         if (!n->left && !n->right) out.push_back(n);
>         leaves(n->left, out); leaves(n->right, out);
>     }
> public:
>     vector<vector<int>> allRootToLeaf(TreeNode* root) {
>         unordered_map<TreeNode*, TreeNode*> parent;
>         queue<TreeNode*> q; q.push(root); parent[root] = nullptr;
>         while (!q.empty()) {
>             TreeNode* x = q.front(); q.pop();
>             for (TreeNode* c : {x->left, x->right}) if (c) { parent[c] = x; q.push(c); }
>         }
>         vector<TreeNode*> ls;
>         leaves(root, ls);
>         vector<vector<int>> paths;
>         for (TreeNode* leaf : ls) {  // walk each leaf up to the root separately
>             vector<int> path;
>             for (TreeNode* x = leaf; x; x = parent[x]) path.push_back(x->val);
>             reverse(path.begin(), path.end());
>             paths.push_back(path);
>         }
>         return paths;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dfs(node, path):
>     if node is null: return
>     path.push(node.val)
>     if node is a leaf: save a copy of path
>     else: dfs(node.left, path); dfs(node.right, path)
>     path.pop()
> dfs(root, [])
> ```

> [!info] Complexity
> **Time:** `O(n · h) to copy paths (O(n) traversal)` · **Space:** `O(h) recursion + output`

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
>     void dfs(TreeNode* n, vector<int>& path, vector<vector<int>>& paths) {
>         if (!n) return;
>         path.push_back(n->val);
>         if (!n->left && !n->right) paths.push_back(path);
>         else { dfs(n->left, path, paths); dfs(n->right, path, paths); }
>         path.pop_back();  // backtrack
>     }
> public:
>     vector<vector<int>> allRootToLeaf(TreeNode* root) {
>         vector<vector<int>> paths;
>         vector<int> path;
>         dfs(root, path, paths);
>         return paths;
>     }
> };
> ```

---
[[194-next-smaller-element|← Prev]] · [[00-index|All Problems]] · [[196-remove-duplicates-from-sorted-array|Next →]]
