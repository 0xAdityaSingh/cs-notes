---
number: 180
title: "Top View of BT"
difficulty: Core
topics: [Binary Trees, BFS]
tags: [dsa, binary-trees, bfs]
status: todo
---
# Top View of BT

<span class="badge core">Core</span> <span class="badge topic">Binary Trees</span> <span class="badge topic">BFS</span>

> [!abstract] Problem
> Given the `root` of a binary tree, return its **top view**: the nodes visible when looking at the tree from above, ordered from the leftmost vertical line to the rightmost.
> - The root is on line 0; a left child is one line to the left (−1), a right child one line to the right (+1).
> - If several nodes share a line, the one **closest to the top** is visible (for equal depth, the one further left in level order).

## Examples

> [!example] Example 1
> **Input:** `root = [1, 2, 3, 4, 5, 6, 7]`
> **Output:** `[4, 2, 1, 3, 7]`
> **Explanation:** 5 and 6 sit on line 0, hidden under the root.
> ![[tree-01ff6e03.svg]]

> [!example] Example 2
> **Input:** `root = [1, 2, 3, null, 4, null, null, null, 5, null, 6]`
> **Output:** `[2, 1, 3, 6]`
> **Explanation:** 4 and 5 are hidden; 6 sticks out to the right on line 2.

> [!example] Example 3
> **Input:** `root = [10]`
> **Output:** `[10]`

## Constraints

- `1 <= number of nodes <= 10^5`
- `1 <= Node.val <= 10^5`

## Hints

> [!tip]- Hint 1
> Assign every node its vertical line number. For each line you need the topmost node.

> [!tip]- Hint 2
> A **BFS** visits nodes top to bottom (and left to right within a level), so the first node you meet on each line is the visible one. Keep a map from line to value and insert only if the line is new.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = map line -> (depth, value)
> dfs(node, line, depth):
>     if node is null: return
>     if line not in best or depth < best[line].depth: best[line] = (depth, node.val)
>     dfs(node.left, line - 1, depth + 1)
>     dfs(node.right, line + 1, depth + 1)
> return values of best in line order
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
>     map<int, pair<int, int>> best;  // line -> (depth, value)
>     void dfs(TreeNode* node, int line, int depth) {
>         if (!node) return;
>         auto it = best.find(line);
>         // DFS visits left subtrees first, so a strict < keeps the leftmost node on equal depth
>         if (it == best.end() || depth < it->second.first) best[line] = {depth, node->val};
>         dfs(node->left, line - 1, depth + 1);
>         dfs(node->right, line + 1, depth + 1);
>     }
> public:
>     vector<int> topView(TreeNode* root) {
>         best.clear();
>         dfs(root, 0, 0);
>         vector<int> res;
>         for (auto& [line, dv] : best) res.push_back(dv.second);
>         return res;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> first = map line -> value
> queue = [(root, 0)]
> while queue not empty:
>     (node, line) = queue.pop_front()
>     if line not in first: first[line] = node.val
>     push (node.left, line - 1) and (node.right, line + 1) if present
> return values of first in line order
> ```

> [!info] Complexity
> **Time:** `O(n log n) (O(n) with a line-offset array)` · **Space:** `O(n)`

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
>     vector<int> topView(TreeNode* root) {
>         map<int, int> first;  // line -> first value seen in BFS order
>         queue<pair<TreeNode*, int>> q;
>         if (root) q.push({root, 0});
>         while (!q.empty()) {
>             auto [node, line] = q.front(); q.pop();
>             first.emplace(line, node->val);  // keeps the topmost
>             if (node->left) q.push({node->left, line - 1});
>             if (node->right) q.push({node->right, line + 1});
>         }
>         vector<int> res;
>         for (auto& [line, v] : first) res.push_back(v);
>         return res;
>     }
> };
> ```

---
[[179-flood-fill-algorithm|← Prev]] · [[00-index|All Problems]] · [[181-traversal-techniques|Next →]]
