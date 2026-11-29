---
number: 193
title: "Vertical Order Traversal"
difficulty: Pro
topics: [Binary Trees]
tags: [dsa, binary-trees]
status: todo
---
# Vertical Order Traversal

<span class="badge pro">Pro</span> <span class="badge topic">Binary Trees</span>

> [!abstract] Problem
> Given the `root` of a binary tree, the root is at row 0, column 0; a node at `(row, col)` has its left child at `(row + 1, col - 1)` and right child at `(row + 1, col + 1)`.
> - Return the node values **column by column, left to right**.
> - Within a column, order by row (top to bottom); nodes at the same row and column are ordered by **value**.

## Examples

> [!example] Example 1
> **Input:** `root = [3, 9, 20, null, null, 15, 7]`
> **Output:** `[[9], [3, 15], [20], [7]]`
> ![[tree-e9e54cc1.svg]]

> [!example] Example 2
> **Input:** `root = [1, 2, 3, 4, 6, 5, 7]`
> **Output:** `[[4], [2], [1, 5, 6], [3], [7]]`
> **Explanation:** `5` and `6` share row 2, column 0, so they're sorted by value.
> ![[tree-b73e40c1.svg]]

> [!example] Example 3
> **Input:** `root = [1]`
> **Output:** `[[1]]`

## Constraints

- `1 <= number of nodes <= 1000`
- `0 <= Node.val <= 1000`

## Hints

> [!tip]- Hint 1
> Give every node its `(col, row)` coordinates with any traversal.

> [!tip]- Hint 2
> Collect `(col, row, val)` triples and sort them; consecutive triples with the same `col` form one output column.

## Brute Force

> [!note]- Pseudo Code
> ```
> find minCol and maxCol with a traversal
> for col from minCol to maxCol:
>     traverse the whole tree, collecting (row, val) of nodes in this column
>     sort the collected pairs, append their values as one column
> ```

> [!info] Complexity
> **Time:** `O(w · n + n log n), w = number of columns` · **Space:** `O(n)`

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
>     void bounds(TreeNode* n, int c, int& lo, int& hi) {
>         if (!n) return;
>         lo = min(lo, c); hi = max(hi, c);
>         bounds(n->left, c - 1, lo, hi); bounds(n->right, c + 1, lo, hi);
>     }
>     void collect(TreeNode* n, int r, int c, int want, vector<pair<int, int>>& out) {
>         if (!n) return;
>         if (c == want) out.push_back({r, n->val});
>         collect(n->left, r + 1, c - 1, want, out); collect(n->right, r + 1, c + 1, want, out);
>     }
> public:
>     vector<vector<int>> verticalTraversal(TreeNode* root) {
>         int lo = 0, hi = 0;
>         bounds(root, 0, lo, hi);
>         vector<vector<int>> result;
>         for (int col = lo; col <= hi; col++) {  // one full traversal per column
>             vector<pair<int, int>> cells;
>             collect(root, 0, 0, col, cells);
>             sort(cells.begin(), cells.end());
>             vector<int> column;
>             for (auto& [r, v] : cells) column.push_back(v);
>             result.push_back(column);
>         }
>         return result;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> triples = []
> DFS(node, row, col): append (col, row, val); recurse on children
> sort triples
> group consecutive triples by col into output columns
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(n)`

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
>     void dfs(TreeNode* n, int r, int c, vector<tuple<int, int, int>>& cells) {
>         if (!n) return;
>         cells.push_back({c, r, n->val});
>         dfs(n->left, r + 1, c - 1, cells);
>         dfs(n->right, r + 1, c + 1, cells);
>     }
> public:
>     vector<vector<int>> verticalTraversal(TreeNode* root) {
>         vector<tuple<int, int, int>> cells;  // {col, row, val}
>         dfs(root, 0, 0, cells);
>         sort(cells.begin(), cells.end());  // col, then row, then value
>         vector<vector<int>> result;
>         int prevCol = INT_MIN;
>         for (auto& [c, r, v] : cells) {
>             if (c != prevCol) { result.push_back({}); prevCol = c; }
>             result.back().push_back(v);
>         }
>         return result;
>     }
> };
> ```

---
[[192-detect-a-cycle-in-a-directed-graph|← Prev]] · [[00-index|All Problems]] · [[194-next-smaller-element|Next →]]
