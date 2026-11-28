---
number: 33
title: "Kth Smallest and Largest Element in BST"
difficulty: Core
topics: [Binary Search Trees]
tags: [dsa, binary-search-trees]
status: todo
---
# Kth Smallest and Largest Element in BST

<span class="badge core">Core</span> <span class="badge topic">Binary Search Trees</span>

> [!abstract] Problem
> Given the `root` of a binary search tree and an integer `k`, return `[kth smallest, kth largest]` among the node values.

## Examples

> [!example] Example 1
> **Input:** `root = [3, 1, 4, null, 2]`, `k = 1`
> **Output:** `[1, 4]`
> **Explanation:** Sorted values: `1, 2, 3, 4`.
> ![[tree-74fb956d.svg]]

> [!example] Example 2
> **Input:** `root = [5, 3, 6, 2, 4, null, null, 1]`, `k = 3`
> **Output:** `[3, 4]`
> **Explanation:** Sorted: `1, 2, 3, 4, 5, 6`.

> [!example] Example 3
> **Input:** `root = [7]`, `k = 1`
> **Output:** `[7, 7]`

## Constraints

- `1 <= k <= number of nodes <= 10^4`
- `0 <= Node.val <= 10^4`
- All values are unique.

## Hints

> [!tip]- Hint 1
> An inorder traversal of a BST visits values in **sorted order**.

> [!tip]- Hint 2
> You don't need the whole list: count nodes during inorder and stop at the `k`-th. For the k-th largest, do a **reverse inorder** (right, node, left).

## Brute Force

> [!note]- Pseudo Code
> ```
> values = inorder traversal of the tree (sorted)
> return [values[k - 1], values[n - k]]
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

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
>     void inorder(TreeNode* node, vector<int>& vals) {
>         if (!node) return;
>         inorder(node->left, vals);
>         vals.push_back(node->val);
>         inorder(node->right, vals);
>     }
> public:
>     vector<int> kthSmallestLargest(TreeNode* root, int k) {
>         vector<int> vals;
>         inorder(root, vals);  // sorted because it's a BST
>         return {vals[k - 1], vals[vals.size() - k]};
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> kth(node, reverse):
>     count = 0, answer = -1
>     walk inorder (or reverse inorder), and at each visit:
>         count += 1
>         if count == k: answer = node.val, stop
>     return answer
> return [kth(root, false), kth(root, true)]
> ```

> [!info] Complexity
> **Time:** `O(h + k)` · **Space:** `O(h) recursion`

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
>     void walk(TreeNode* node, int k, bool reverse, int& count, int& answer) {
>         if (!node || count >= k) return;
>         walk(reverse ? node->right : node->left, k, reverse, count, answer);
>         if (++count == k) { answer = node->val; return; }  // stop early
>         walk(reverse ? node->left : node->right, k, reverse, count, answer);
>     }
> public:
>     vector<int> kthSmallestLargest(TreeNode* root, int k) {
>         int count = 0, smallest = -1, largest = -1;
>         walk(root, k, false, count, smallest);
>         count = 0;
>         walk(root, k, true, count, largest);
>         return {smallest, largest};
>     }
> };
> ```

---
[[032-inorder-traversal|← Prev]] · [[00-index|All Problems]] · [[034-set-matrix-zeroes|Next →]]
