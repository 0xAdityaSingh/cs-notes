---
number: 96
title: "Maximum Width of BT"
difficulty: Pro
topics: [Binary Trees, BFS]
tags: [dsa, binary-trees, bfs]
status: todo
---
# Maximum Width of BT

<span class="badge pro">Pro</span> <span class="badge topic">Binary Trees</span> <span class="badge topic">BFS</span>

> [!abstract] Problem
> Given the `root` of a binary tree, return its **maximum width**.
> - The width of a level is the number of positions between its **leftmost and rightmost non-null nodes**, counting the null positions in between as if the tree were complete.
> - The answer fits in a 32-bit signed integer.

## Examples

> [!example] Example 1
> **Input:** `root = [1, 3, 2, 5, 3, null, 9]`
> **Output:** `4`
> **Explanation:** The last level spans `5, 3, null, 9`.
> ![[tree-c5a89258.svg]]

> [!example] Example 2
> **Input:** `root = [1, 3, 2, 5, null, null, 9, 6, null, 7]`
> **Output:** `7`
> **Explanation:** The last level spans `6` to `7`, with 5 null positions between them.
> ![[tree-9e8e04f8.svg]]

> [!example] Example 3
> **Input:** `root = [1, 3, 2, 5]`
> **Output:** `2`
> **Explanation:** Level 2 is `3, 2`; level 3 has only `5`.

## Constraints

- `1 <= number of nodes <= 3000`
- `-100 <= Node.val <= 100`

## Hints

> [!tip]- Hint 1
> Imagine numbering positions as in a heap: the root is 0, a node at `i` has children `2i + 1` and `2i + 2`. The width of a level is `last index - first index + 1`.

> [!tip]- Hint 2
> Do a level-order traversal carrying each node's index. Indices grow fast on deep trees, so subtract the level's first index from every index on that level to keep them small.

## Brute Force

> [!note]- Pseudo Code
> ```
> level = [root]
> best = 0
> while level has a non-null node:
>     first, last = positions of the first and last non-null entries
>     best = max(best, last - first + 1)
>     next = []
>     for each entry in level[first..last]:
>         if entry is null: append null, null
>         else: append entry.left, entry.right
>     level = next
> return best
> ```

> [!info] Complexity
> **Time:** `O(2^h) (materialises every null position)` · **Space:** `O(2^h)`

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
>     int widthOfBinaryTree(TreeNode* root) {
>         vector<TreeNode*> level = {root};
>         int best = 0;
>         while (true) {
>             int first = -1, last = -1;
>             for (int i = 0; i < (int)level.size(); i++)
>                 if (level[i]) { if (first < 0) first = i; last = i; }
>             if (first < 0) break;
>             best = max(best, last - first + 1);
>             vector<TreeNode*> next;
>             for (int i = first; i <= last; i++) {  // nulls inside the span keep their children's slots
>                 next.push_back(level[i] ? level[i]->left : nullptr);
>                 next.push_back(level[i] ? level[i]->right : nullptr);
>             }
>             level = next;
>         }
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> queue = [(root, 0)]
> best = 0
> while queue not empty:
>     size = queue.size, base = index of queue.front
>     for each of the size entries (node, idx):
>         idx = idx - base                       // normalise to keep numbers small
>         if first of level: first = idx
>         last = idx
>         if node.left:  push (node.left,  2*idx + 1)
>         if node.right: push (node.right, 2*idx + 2)
>     best = max(best, last - first + 1)
> return best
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
>     int widthOfBinaryTree(TreeNode* root) {
>         if (!root) return 0;
>         queue<pair<TreeNode*, unsigned long long>> q;
>         q.push({root, 0});
>         int best = 0;
>         while (!q.empty()) {
>             int size = q.size();
>             unsigned long long base = q.front().second, first = 0, last = 0;
>             for (int i = 0; i < size; i++) {
>                 auto [node, idx] = q.front(); q.pop();
>                 idx -= base;  // relative index: stays small however deep the tree is
>                 if (i == 0) first = idx;
>                 last = idx;
>                 if (node->left) q.push({node->left, 2 * idx + 1});
>                 if (node->right) q.push({node->right, 2 * idx + 2});
>             }
>             best = max(best, (int)(last - first + 1));
>         }
>         return best;
>     }
> };
> ```

---
[[095-coin-change-ii|← Prev]] · [[00-index|All Problems]] · [[097-longest-consecutive-sequence-in-an-array|Next →]]
