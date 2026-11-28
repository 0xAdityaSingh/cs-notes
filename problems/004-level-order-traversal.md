---
number: 4
title: "Level Order Traversal"
difficulty: Core
topics: [Binary Trees, BFS]
tags: [dsa, binary-trees, bfs]
status: todo
---
# Level Order Traversal

<span class="badge core">Core</span> <span class="badge topic">Binary Trees</span> <span class="badge topic">BFS</span>

> [!abstract] Problem
> Given the `root` of a binary tree, return its **level order traversal**: node values level by level, from left to right within each level.

## Examples

> [!example] Example 1
> **Input:** `root = [3, 9, 20, null, null, 15, 7]`
> **Output:** `[[3], [9, 20], [15, 7]]`
> ![[tree-e9e54cc1.svg]]

> [!example] Example 2
> **Input:** `root = [1, 2, 3, 4, 5, 6, 7]`
> **Output:** `[[1], [2, 3], [4, 5, 6, 7]]`
> **Explanation:** A complete tree with three full levels.

> [!example] Example 3
> **Input:** `root = []`
> **Output:** `[]`
> **Explanation:** An empty tree has no levels.

## Constraints

- `0 <= number of nodes <= 10^4`
- `-10^3 <= Node.val <= 10^3`

## Hints

> [!tip]- Hint 1
> DFS goes deep first, which mixes levels together. Which data structure processes nodes in the **order they were discovered**?

> [!tip]- Hint 2
> Use a **queue** (BFS). At the start of each round, the queue's size is exactly the number of nodes on the current level: pop that many, and push their children for the next level.

## Brute Force

> [!note]- Pseudo Code
> ```
> h = height(root)
> result = []
> for d from 1 to h:
>     level = []
>     collect(root, d, level)
>     result.append(level)
> return result
>
> collect(node, d, level):
>     if node is null: return
>     if d == 1: level.append(node.val); return
>     collect(node.left, d - 1, level)
>     collect(node.right, d - 1, level)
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
>
> class Solution {
>     int height(TreeNode* node) {
>         return node ? 1 + max(height(node->left), height(node->right)) : 0;
>     }
>     void collect(TreeNode* node, int d, vector<int>& level) {
>         if (!node) return;
>         if (d == 1) { level.push_back(node->val); return; }
>         collect(node->left, d - 1, level);
>         collect(node->right, d - 1, level);
>     }
> public:
>     vector<vector<int>> levelOrder(TreeNode* root) {
>         vector<vector<int>> result;
>         int h = height(root);
>         for (int d = 1; d <= h; d++) {  // walk from the root once per level
>             vector<int> level;
>             collect(root, d, level);
>             result.push_back(level);
>         }
>         return result;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> if root is null: return []
> result = []
> queue = [root]
> while queue not empty:
>     size = queue.size
>     level = []
>     repeat size times:
>         node = queue.pop_front()
>         level.append(node.val)
>         if node.left:  queue.push(node.left)
>         if node.right: queue.push(node.right)
>     result.append(level)
> return result
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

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
>
> class Solution {
> public:
>     vector<vector<int>> levelOrder(TreeNode* root) {
>         vector<vector<int>> result;
>         if (!root) return result;
>         queue<TreeNode*> q;
>         q.push(root);
>         while (!q.empty()) {
>             int size = q.size();  // nodes on this level
>             vector<int> level;
>             for (int i = 0; i < size; i++) {
>                 TreeNode* node = q.front(); q.pop();
>                 level.push_back(node->val);
>                 if (node->left) q.push(node->left);
>                 if (node->right) q.push(node->right);
>             }
>             result.push_back(level);
>         }
>         return result;
>     }
> };
> ```

---
[[003-reverse-a-ll|← Prev]] · [[00-index|All Problems]] · [[005-number-of-islands|Next →]]
