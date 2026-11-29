---
number: 204
title: "Zig Zag or Spiral Traversal"
difficulty: Core
topics: [Binary Trees, BFS]
tags: [dsa, binary-trees, bfs]
status: todo
---
# Zig Zag or Spiral Traversal

<span class="badge core">Core</span> <span class="badge topic">Binary Trees</span> <span class="badge topic">BFS</span>

> [!abstract] Problem
> Given the `root` of a binary tree, return its **zigzag level order traversal**: the first level left to right, the next level right to left, then left to right again, alternating.

## Examples

> [!example] Example 1
> **Input:** `root = [3, 9, 20, null, null, 15, 7]`
> **Output:** `[[3], [20, 9], [15, 7]]`
> **Explanation:** Level 2 is read right to left.
> ![[tree-e9e54cc1.svg]]

> [!example] Example 2
> **Input:** `root = [1, 2, 3, 4, 5, 6, 7]`
> **Output:** `[[1], [3, 2], [4, 5, 6, 7]]`

> [!example] Example 3
> **Input:** `root = []`
> **Output:** `[]`
> **Explanation:** Empty tree.

## Constraints

- `0 <= number of nodes <= 2000`
- `-100 <= Node.val <= 100`

## Hints

> [!tip]- Hint 1
> It's an ordinary level-order traversal where every **second level is reversed**.

> [!tip]- Hint 2
> Run BFS one level at a time. For a level of size `k`, write node `i` into position `i` (left-to-right levels) or `k - 1 - i` (right-to-left levels) of that level's array, so no separate reverse is needed.

## Brute Force

> [!note]- Pseudo Code
> ```
> h = height(root)
> result = []
> for d from 1 to h:
>     level = []
>     collect(root, d, level)        // DFS down from the root each time
>     if d is even: reverse level
>     result.append(level)
> return result
> ```

> [!info] Complexity
> **Time:** `O(n · h), O(n²) for a skewed tree` · **Space:** `O(h) recursion`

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
>     void collect(TreeNode* n, int d, vector<int>& level) {
>         if (!n) return;
>         if (d == 1) { level.push_back(n->val); return; }
>         collect(n->left, d - 1, level);
>         collect(n->right, d - 1, level);
>     }
> public:
>     vector<vector<int>> zigzagLevelOrder(TreeNode* root) {
>         vector<vector<int>> result;
>         int h = height(root);
>         for (int d = 1; d <= h; d++) {  // walk from the root once per level
>             vector<int> level;
>             collect(root, d, level);
>             if (d % 2 == 0) reverse(level.begin(), level.end());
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
> queue = [root], leftToRight = true
> while queue not empty:
>     k = queue.size, level = array of k
>     for i from 0 to k-1:
>         node = queue.pop_front()
>         level[leftToRight ? i : k-1-i] = node.val
>         push node's children
>     result.append(level), leftToRight = !leftToRight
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
> class Solution {
> public:
>     vector<vector<int>> zigzagLevelOrder(TreeNode* root) {
>         vector<vector<int>> result;
>         if (!root) return result;
>         queue<TreeNode*> q; q.push(root);
>         bool leftToRight = true;
>         while (!q.empty()) {
>             int k = q.size();
>             vector<int> level(k);
>             for (int i = 0; i < k; i++) {
>                 TreeNode* node = q.front(); q.pop();
>                 level[leftToRight ? i : k - 1 - i] = node->val;  // place directly, no reverse
>                 if (node->left) q.push(node->left);
>                 if (node->right) q.push(node->right);
>             }
>             result.push_back(level);
>             leftToRight = !leftToRight;
>         }
>         return result;
>     }
> };
> ```

---
[[203-bipartite-graph|← Prev]] · [[00-index|All Problems]] · [[205-merge-k-sorted-arrays|Next →]]
