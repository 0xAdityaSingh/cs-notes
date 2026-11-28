---
number: 20
title: "Maximum Path Sum"
difficulty: Pro
topics: [Binary Trees]
tags: [dsa, binary-trees]
status: todo
---
# Maximum Path Sum

<span class="badge pro">Pro</span> <span class="badge topic">Binary Trees</span>

> [!abstract] Problem
> A **path** in a binary tree is a sequence of nodes where each adjacent pair is connected by an edge; a node appears at most once. The path doesn't have to pass through the root.
>
> Given the `root`, return the **maximum sum** of node values over any non-empty path.

## Examples

> [!example] Example 1
> **Input:** `root = [1, 2, 3]`
> **Output:** `6`
> **Explanation:** Path `2 → 1 → 3`.

> [!example] Example 2
> **Input:** `root = [-10, 9, 20, null, null, 15, 7]`
> **Output:** `42`
> **Explanation:** Path `15 → 20 → 7`.
> ![[tree-adfb077c.svg]]

> [!example] Example 3
> **Input:** `root = [-3]`
> **Output:** `-3`
> **Explanation:** A path must contain at least one node.

## Constraints

- `1 <= number of nodes <= 3 * 10^4`
- `-1000 <= Node.val <= 1000`

## Hints

> [!tip]- Hint 1
> Every path has one **highest** node where it turns. For that node, the best path is `node.val + best downward gain on the left + best on the right`.

> [!tip]- Hint 2
> Write `gain(node)` returning the best downward path starting at `node`, clamping negative child gains to `0`. While computing it, update a global answer with `node.val + left + right`.

## Brute Force

> [!note]- Pseudo Code
> ```
> down(node):              // best path going straight down from node
>     if node is null: return 0
>     return node.val + max(0, down(node.left), down(node.right))
>
> best = -infinity
> for every node in the tree:
>     best = max(best, node.val + max(0, down(node.left)) + max(0, down(node.right)))
> return best
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(h) recursion`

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
>     int down(TreeNode* node) {
>         if (!node) return 0;
>         return node->val + max({0, down(node->left), down(node->right)});
>     }
>     void visit(TreeNode* node, int& best) {
>         if (!node) return;
>         // treat node as the turning point; recomputes down() every time
>         best = max(best, node->val + max(0, down(node->left)) + max(0, down(node->right)));
>         visit(node->left, best);
>         visit(node->right, best);
>     }
> public:
>     int maxPathSum(TreeNode* root) {
>         int best = INT_MIN;
>         visit(root, best);
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> best = -infinity
> gain(node):
>     if node is null: return 0
>     left  = max(0, gain(node.left))
>     right = max(0, gain(node.right))
>     best = max(best, node.val + left + right)   // path turning at node
>     return node.val + max(left, right)          // path continuing upward
> gain(root)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(h) recursion`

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
>     int best = INT_MIN;
>     int gain(TreeNode* node) {
>         if (!node) return 0;
>         int left = max(0, gain(node->left));
>         int right = max(0, gain(node->right));
>         best = max(best, node->val + left + right);  // turn here
>         return node->val + max(left, right);         // or keep going up one side
>     }
> public:
>     int maxPathSum(TreeNode* root) {
>         gain(root);
>         return best;
>     }
> };
> ```

---
[[019-rotten-oranges|← Prev]] · [[00-index|All Problems]] · [[021-3-sum|Next →]]
