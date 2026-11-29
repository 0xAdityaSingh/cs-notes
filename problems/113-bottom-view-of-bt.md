---
number: 113
title: "Bottom View of BT"
difficulty: Core
topics: [Binary Trees]
tags: [dsa, binary-trees]
status: todo
---
# Bottom View of BT

<span class="badge core">Core</span> <span class="badge topic">Binary Trees</span>

> [!abstract] Problem
> Given the `root` of a binary tree, return its **bottom view**: the nodes you see when looking at the tree from below, ordered from the leftmost vertical line to the rightmost.
> - The root is on vertical line 0; a left child is one line left (`hd - 1`), a right child one line right (`hd + 1`).
> - On each vertical line, take the **deepest** node. If two nodes share the line and depth, take the one that comes **later in level order**.

## Examples

> [!example] Example 1
> **Input:** `root = [20, 8, 22, 5, 3, null, 25, null, null, 10, 14]`
> **Output:** `[5, 10, 3, 14, 25]`
> **Explanation:** Lines -2…2 show 5, 10, 3, 14 and 25.
> ![[tree-8c86decf.svg]]

> [!example] Example 2
> **Input:** `root = [1, 2, 3, 4, 5, 6, 7]`
> **Output:** `[4, 2, 6, 3, 7]`
> **Explanation:** On line 0, nodes 5 and 6 are both at depth 2; 6 comes later in level order.

> [!example] Example 3
> **Input:** `root = [1]`
> **Output:** `[1]`

## Constraints

- `1 <= number of nodes <= 10^5`
- `1 <= Node.val <= 10^5`

## Hints

> [!tip]- Hint 1
> Label every node with its horizontal distance `hd` and depth. The answer for each `hd` is the node with the greatest depth.

> [!tip]- Hint 2
> A **BFS** visits nodes by increasing depth (and left to right within a depth), so if you overwrite `map[hd] = node` during BFS, the last write is exactly the node the bottom view shows.

## Brute Force

> [!note]- Pseudo Code
> ```
> collect (hd, depth, bfsIndex, val) for every node with a BFS
> for each distinct hd from smallest to largest:
>     scan all nodes, keep the one with max depth (ties: max bfsIndex)
>     append its value
> ```

> [!info] Complexity
> **Time:** `O(n · w), w = number of vertical lines` · **Space:** `O(n)`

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
> public:
>     vector<int> bottomView(TreeNode* root) {
>         vector<array<int, 4>> all;  // {hd, depth, bfs index, value}
>         queue<tuple<TreeNode*, int, int>> q;
>         if (root) q.push({root, 0, 0});
>         while (!q.empty()) {
>             auto [node, hd, d] = q.front(); q.pop();
>             all.push_back({hd, d, (int)all.size(), node->val});
>             if (node->left) q.push({node->left, hd - 1, d + 1});
>             if (node->right) q.push({node->right, hd + 1, d + 1});
>         }
>         set<int> lines;
>         for (auto& a : all) lines.insert(a[0]);
>         vector<int> out;
>         for (int hd : lines) {  // rescan every node for every line
>             array<int, 4> best = {0, -1, -1, 0};
>             for (auto& a : all)
>                 if (a[0] == hd && make_pair(a[1], a[2]) > make_pair(best[1], best[2])) best = a;
>             out.push_back(best[3]);
>         }
>         return out;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> map = ordered map hd -> value
> queue = [(root, 0)]
> while queue not empty:
>     (node, hd) = queue.pop_front()
>     map[hd] = node.val            // later and deeper nodes overwrite
>     push (left, hd - 1), (right, hd + 1)
> return values of map in key order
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
> public:
>     vector<int> bottomView(TreeNode* root) {
>         map<int, int> bottom;  // hd -> value seen last in BFS order
>         queue<pair<TreeNode*, int>> q;
>         if (root) q.push({root, 0});
>         while (!q.empty()) {
>             auto [node, hd] = q.front(); q.pop();
>             bottom[hd] = node->val;
>             if (node->left) q.push({node->left, hd - 1});
>             if (node->right) q.push({node->right, hd + 1});
>         }
>         vector<int> out;
>         for (auto& [hd, v] : bottom) out.push_back(v);
>         return out;
>     }
> };
> ```

---
[[112-search-in-rotated-sorted-array-ii|← Prev]] · [[00-index|All Problems]] · [[114-maximum-sum-of-non-adjacent-elements|Next →]]
