---
number: 332
title: "Binary Tree Vertical Order Traversal"
difficulty: Core
topics: [Binary Trees, BFS]
tags: [dsa, binary-trees, bfs]
status: todo
---
# Binary Tree Vertical Order Traversal

<span class="badge core">Core</span> <span class="badge topic">Binary Trees</span> <span class="badge topic">BFS</span>

> [!abstract] Problem
> Given the `root` of a binary tree, return its **vertical order traversal**: node values column by column from left to right. The root is column `0`; a left child is one column left, a right child one column right.
> - Within a column, list nodes **top to bottom**.
> - Nodes in the same row and column are listed **left to right**.

## Examples

> [!example] Example 1
> **Input:** `root = [3, 9, 20, null, null, 15, 7]`
> **Output:** `[[9], [3, 15], [20], [7]]`
> ![[tree-e9e54cc1.svg]]

> [!example] Example 2
> **Input:** `root = [3, 9, 8, 4, 0, 1, 7]`
> **Output:** `[[4], [9], [3, 0, 1], [8], [7]]`
> **Explanation:** 0 (from 9) and 1 (from 8) share column 0 and row 2; 0 is further left in the tree, so it comes first.

> [!example] Example 3
> **Input:** `root = []`
> **Output:** `[]`

## Constraints

- `0 <= number of nodes <= 100`
- `-100 <= Node.val <= 100`

## Hints

> [!tip]- Hint 1
> BFS visits nodes top to bottom and, within a row, left to right, which is exactly the order needed inside each column.

> [!tip]- Hint 2
> Push `(node, column)` pairs through a queue and append each value to `cols[column]`. Track the smallest and largest column to output without sorting.

## Brute Force

> [!note]- Pseudo Code
> ```
> dfs(node, row, col) in preorder, recording (col, row, visit order, val)
> stable-sort the records by (col, row)
> group consecutive records with the same col
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(n)`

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
>     vector<tuple<int, int, int, int>> rec;  // col, row, preorder index, value
>     void dfs(TreeNode* node, int row, int col) {
>         if (!node) return;
>         rec.push_back({col, row, (int)rec.size(), node->val});
>         dfs(node->left, row + 1, col - 1);
>         dfs(node->right, row + 1, col + 1);
>     }
> public:
>     vector<vector<int>> verticalOrder(TreeNode* root) {
>         rec.clear();
>         dfs(root, 0, 0);
>         sort(rec.begin(), rec.end());  // preorder index breaks ties left to right
>         vector<vector<int>> res;
>         for (size_t i = 0; i < rec.size(); i++) {
>             if (i == 0 || get<0>(rec[i]) != get<0>(rec[i - 1])) res.push_back({});
>             res.back().push_back(get<3>(rec[i]));
>         }
>         return res;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> if root is null: return []
> cols = map col -> list, queue = [(root, 0)], lo = hi = 0
> while queue not empty:
>     (node, c) = pop front
>     cols[c].append(node.val), lo = min(lo, c), hi = max(hi, c)
>     push (node.left, c - 1) and (node.right, c + 1) if present
> return [cols[c] for c in lo..hi]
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
>     vector<vector<int>> verticalOrder(TreeNode* root) {
>         if (!root) return {};
>         unordered_map<int, vector<int>> cols;
>         queue<pair<TreeNode*, int>> q;
>         q.push({root, 0});
>         int lo = 0, hi = 0;
>         while (!q.empty()) {  // BFS gives top-to-bottom, left-to-right order
>             auto [node, c] = q.front(); q.pop();
>             cols[c].push_back(node->val);
>             lo = min(lo, c); hi = max(hi, c);
>             if (node->left) q.push({node->left, c - 1});
>             if (node->right) q.push({node->right, c + 1});
>         }
>         vector<vector<int>> res;
>         for (int c = lo; c <= hi; c++) res.push_back(cols[c]);
>         return res;
>     }
> };
> ```

---
[[331-sum-of-subarray-minimums|← Prev]] · [[00-index|All Problems]] · [[333-check-if-the-array-is-sorted-ii|Next →]]
